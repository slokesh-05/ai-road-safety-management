from io import BytesIO

import pytest

from app import create_app
from app.extensions import db
from app.models import User
from config import TestingConfig


@pytest.fixture
def app():
    application = create_app(TestingConfig)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def citizen(app):
    user = User(
        full_name="Test Citizen",
        email="test@example.com",
        phone="1234567890",
        role="citizen",
    )
    user.set_password("Password123")
    db.session.add(user)
    db.session.commit()
    return user


@pytest.fixture
def login(client, citizen):
    response = client.post(
        "/auth/login",
        data={"email": citizen.email, "password": "Password123"},
        follow_redirects=True,
    )
    return response


@pytest.fixture
def image_file():
    return (BytesIO(b"fake-image-bytes"), "road.jpg")
