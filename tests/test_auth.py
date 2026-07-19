from app.models import PasswordResetToken, User


def test_register_user(client):
    response = client.post(
        "/auth/register",
        data={
            "full_name": "Jane Doe",
            "phone": "9876543210",
            "email": "jane@example.com",
            "password": "Password123",
            "confirm_password": "Password123",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert User.query.filter_by(email="jane@example.com").first() is not None


def test_login_user(client, citizen):
    response = client.post(
        "/auth/login",
        data={"email": citizen.email, "password": "Password123"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Citizen dashboard" in response.data


def test_forgot_password_creates_token(client, citizen):
    response = client.post(
        "/auth/forgot-password",
        data={"email": citizen.email},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert PasswordResetToken.query.filter_by(user_id=citizen.id).first() is not None
