from __future__ import annotations

from datetime import UTC, datetime

from app.extensions import db


class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    subject = db.Column(db.String(180), nullable=False)
    message = db.Column(db.Text, nullable=False)
    channel = db.Column(db.String(20), nullable=False, default="email")
    status = db.Column(db.String(20), nullable=False, default="queued")
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))
    delivered_at = db.Column(db.DateTime, nullable=True)

    user = db.relationship("User", back_populates="notifications")
