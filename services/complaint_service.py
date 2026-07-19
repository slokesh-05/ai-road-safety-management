from __future__ import annotations

import math
from uuid import uuid4

from flask import current_app, url_for

from app.extensions import db
from app.models import Complaint, ComplaintImage, User
from services.notification_service import NotificationService
from utils.file_utils import save_upload


class ComplaintService:
    DAMAGE_WEIGHTS = {
        "pothole": 1.0,
        "longitudinal_crack": 0.7,
        "transverse_crack": 0.6,
        "alligator_crack": 0.9,
    }

    ROAD_WEIGHTS = {
        "residential": 0.7,
        "urban_arterial": 0.85,
        "highway": 1.0,
        "rural": 0.6,
    }

    @classmethod
    def create_complaint(cls, user: User, form) -> Complaint:
        severity = cls.estimate_severity(form.damage_type.data, form.road_type.data)
        priority = cls.priority_from_severity(severity)
        duplicate_confidence = cls.find_duplicate_confidence(
            float(form.latitude.data),
            float(form.longitude.data),
            form.damage_type.data,
        )

        landmark = (form.landmark.data or "").strip()
        address_text = (form.address_text.data or "").strip()

        complaint = Complaint(
            complaint_code=f"RDC-{uuid4().hex[:10].upper()}",
            citizen_id=user.id,
            title=form.title.data.strip(),
            description=form.description.data.strip(),
            road_type=form.road_type.data,
            damage_type=form.damage_type.data,
            latitude=float(form.latitude.data),
            longitude=float(form.longitude.data),
            landmark=landmark or None,
            address_text=address_text or None,
            severity_score=severity,
            priority_level=priority,
            duplicate_confidence=duplicate_confidence,
        )
        db.session.add(complaint)
        db.session.flush()

        file_meta = save_upload(form.image.data, current_app.config["UPLOAD_FOLDER"])
        image = ComplaintImage(
            complaint_id=complaint.id,
            file_name=file_meta["file_name"],
            original_name=file_meta["original_name"],
            content_type=file_meta["content_type"],
            file_size=file_meta["file_size"],
        )
        db.session.add(image)
        db.session.commit()

        NotificationService.queue_email(
            user=user,
            subject="Road complaint submitted",
            message=(
                f"Complaint {complaint.complaint_code} has been submitted with "
                f"{complaint.priority_level} priority."
            ),
        )

        return complaint

    @classmethod
    def estimate_severity(cls, damage_type: str, road_type: str) -> float:
        damage_weight = cls.DAMAGE_WEIGHTS.get(damage_type, 0.5)
        road_weight = cls.ROAD_WEIGHTS.get(road_type, 0.5)
        severity = 100 * ((damage_weight * 0.65) + (road_weight * 0.35))
        return round(severity, 2)

    @staticmethod
    def priority_from_severity(severity: float) -> str:
        if severity >= 85:
            return "critical"
        if severity >= 70:
            return "high"
        if severity >= 50:
            return "medium"
        return "low"

    @staticmethod
    def find_duplicate_confidence(latitude: float, longitude: float, damage_type: str) -> float:
        nearby = Complaint.query.filter_by(damage_type=damage_type).all()
        best_score = 0.0
        for complaint in nearby:
            distance = ComplaintService._haversine_km(
                latitude,
                longitude,
                complaint.latitude,
                complaint.longitude,
            )
            if distance <= 0.2:
                candidate = max(0.0, 100 - (distance * 500))
                best_score = max(best_score, candidate)
        return round(best_score, 2)

    @staticmethod
    def _haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        radius = 6371.0
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        a_value = (
            math.sin(delta_lat / 2) ** 2
            + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon / 2) ** 2
        )
        c_value = 2 * math.atan2(math.sqrt(a_value), math.sqrt(1 - a_value))
        return radius * c_value

    @staticmethod
    def citizen_statistics(user_id: int) -> dict:
        complaints = Complaint.query.filter_by(citizen_id=user_id).all()
        return {
            "total": len(complaints),
            "open": len([item for item in complaints if item.status in {"submitted", "under_review"}]),
            "completed": len([item for item in complaints if item.status == "completed"]),
            "critical": len([item for item in complaints if item.priority_level == "critical"]),
        }

    @staticmethod
    def global_statistics() -> dict:
        complaints = Complaint.query.all()
        return {
            "total": len(complaints),
            "critical": len([item for item in complaints if item.priority_level == "critical"]),
            "pending": len([item for item in complaints if item.status == "submitted"]),
        }

    @staticmethod
    def as_json_for_user(user: User) -> list[dict]:
        if user.is_admin():
            complaints = Complaint.query.order_by(Complaint.created_at.desc()).all()
        else:
            complaints = (
                Complaint.query.filter_by(citizen_id=user.id)
                .order_by(Complaint.created_at.desc())
                .all()
            )
        return [
            {
                "id": complaint.id,
                "complaint_code": complaint.complaint_code,
                "title": complaint.title,
                "status": complaint.status,
                "priority_level": complaint.priority_level,
                "severity_score": complaint.severity_score,
                "duplicate_confidence": complaint.duplicate_confidence,
                "detail_url": url_for("citizen.complaint_detail", complaint_id=complaint.id),
            }
            for complaint in complaints
        ]
