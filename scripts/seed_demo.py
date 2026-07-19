from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app import create_app
from app.extensions import db
from app.models import User

app = create_app()

with app.app_context():
    if User.query.filter_by(email="citizen@roadcare.ai").first() is None:
        user = User(
            full_name="Demo Citizen",
            email="citizen@roadcare.ai",
            phone="9999999999",
            role="citizen",
            address="Demo Ward 1",
        )
        user.set_password("Password123")
        db.session.add(user)
        db.session.commit()
        print("Created demo citizen account.")
    else:
        print("Demo citizen already exists.")
