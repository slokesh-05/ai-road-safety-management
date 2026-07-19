from flask import Blueprint, render_template

from app.models.complaint import Complaint

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    recent_complaints = Complaint.query.order_by(Complaint.created_at.desc()).limit(5).all()
    return render_template("home.html", recent_complaints=recent_complaints)
