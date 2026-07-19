from datetime import UTC, datetime

from flask import current_app
from flask_mail import Message

from app.extensions import db, mail
from app.models import Notification, User


class NotificationService:
    @staticmethod
    def queue_email(user: User, subject: str, message: str) -> Notification:
        notification = Notification(
            user_id=user.id,
            subject=subject,
            message=message,
            channel="email",
            status="queued",
        )
        db.session.add(notification)
        db.session.commit()

        if current_app.config.get("MAIL_USERNAME"):
            mail_message = Message(
                subject=subject,
                recipients=[user.email],
                body=message,
            )
            mail.send(mail_message)
            notification.status = "sent"
            notification.delivered_at = datetime.now(UTC)
            db.session.commit()
        else:
            current_app.logger.info("Email queued for %s: %s", user.email, subject)

        return notification
