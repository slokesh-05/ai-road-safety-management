from __future__ import annotations

from datetime import UTC, datetime

from app.extensions import db


class Complaint(db.Model):
    __tablename__ = "complaints"

    id = db.Column(db.Integer, primary_key=True)
    complaint_code = db.Column(db.String(24), nullable=False, unique=True, index=True)
    citizen_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    title = db.Column(db.String(160), nullable=False)
    description = db.Column(db.Text, nullable=False)
    road_type = db.Column(db.String(50), nullable=False)
    damage_type = db.Column(db.String(50), nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    landmark = db.Column(db.String(180), nullable=True)
    address_text = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(30), nullable=False, default="submitted", index=True)
    severity_score = db.Column(db.Float, nullable=False, default=0.0)
    priority_level = db.Column(db.String(20), nullable=False, default="pending_review")
    duplicate_confidence = db.Column(db.Float, nullable=False, default=0.0)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC), index=True)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
    )

    citizen = db.relationship("User", back_populates="complaints")
    images = db.relationship(
        "ComplaintImage",
        back_populates="complaint",
        cascade="all, delete-orphan",
        lazy="joined",
    )


class ComplaintImage(db.Model):
    __tablename__ = "complaint_images"

    id = db.Column(db.Integer, primary_key=True)
    complaint_id = db.Column(db.Integer, db.ForeignKey("complaints.id"), nullable=False, index=True)
    file_name = db.Column(db.String(255), nullable=False)
    original_name = db.Column(db.String(255), nullable=False)
    content_type = db.Column(db.String(80), nullable=False)
    file_size = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))

    complaint = db.relationship("Complaint", back_populates="images")
