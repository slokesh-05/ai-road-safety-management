from flask import Blueprint, abort, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from app.forms import ComplaintForm
from app.models import Complaint
from services.complaint_service import ComplaintService
from utils.decorators import citizen_required

citizen_bp = Blueprint("citizen", __name__, url_prefix="/citizen")


@citizen_bp.route("/dashboard")
@login_required
@citizen_required
def dashboard():
    complaints = (
        Complaint.query.filter_by(citizen_id=current_user.id)
        .order_by(Complaint.created_at.desc())
        .all()
    )
    stats = ComplaintService.citizen_statistics(current_user.id)
    return render_template("citizen/dashboard.html", complaints=complaints, stats=stats)


@citizen_bp.route("/complaints/new", methods=["GET", "POST"])
@login_required
@citizen_required
def new_complaint():
    form = ComplaintForm()
    if form.validate_on_submit():
        complaint = ComplaintService.create_complaint(current_user, form)
        flash(f"Complaint {complaint.complaint_code} submitted successfully.", "success")
        return redirect(url_for("citizen.complaint_detail", complaint_id=complaint.id))

    return render_template("citizen/new_complaint.html", form=form)


@citizen_bp.route("/complaints")
@login_required
@citizen_required
def complaint_history():
    complaints = (
        Complaint.query.filter_by(citizen_id=current_user.id)
        .order_by(Complaint.created_at.desc())
        .all()
    )
    return render_template("citizen/complaint_history.html", complaints=complaints)


@citizen_bp.route("/complaints/<int:complaint_id>")
@login_required
@citizen_required
def complaint_detail(complaint_id):
    complaint = Complaint.query.get_or_404(complaint_id)
    if complaint.citizen_id != current_user.id and not current_user.is_admin():
        abort(403)
    return render_template("citizen/complaint_detail.html", complaint=complaint)
