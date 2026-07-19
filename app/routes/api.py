from flask import Blueprint, jsonify
from flask_login import current_user, login_required

from services.complaint_service import ComplaintService

api_bp = Blueprint("api", __name__)


@api_bp.get("/complaints")
@login_required
def complaints():
    results = ComplaintService.as_json_for_user(current_user)
    return jsonify({"data": results})


@api_bp.get("/dashboard/stats")
@login_required
def dashboard_stats():
    if current_user.role == "citizen":
        stats = ComplaintService.citizen_statistics(current_user.id)
    else:
        stats = ComplaintService.global_statistics()
    return jsonify({"data": stats})
