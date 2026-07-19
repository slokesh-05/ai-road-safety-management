from app.models import Complaint


def test_create_complaint(client, login, image_file):
    response = client.post(
        "/citizen/complaints/new",
        data={
            "title": "Large pothole near school",
            "description": "The pothole has widened and creates a risk for two-wheelers.",
            "road_type": "urban_arterial",
            "damage_type": "pothole",
            "latitude": "12.971600",
            "longitude": "77.594600",
            "landmark": "Near public school gate",
            "address_text": "MG Road",
            "image": image_file,
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    complaint = Complaint.query.first()
    assert complaint is not None
    assert complaint.priority_level in {"high", "critical"}


def test_api_returns_citizen_complaints(client, login, image_file):
    client.post(
        "/citizen/complaints/new",
        data={
            "title": "Road crack",
            "description": "A transverse crack is growing across the lane and needs inspection.",
            "road_type": "residential",
            "damage_type": "transverse_crack",
            "latitude": "12.971700",
            "longitude": "77.594700",
            "landmark": "Ward office",
            "address_text": "Church Street",
            "image": image_file,
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    response = client.get("/api/complaints")
    payload = response.get_json()

    assert response.status_code == 200
    assert len(payload["data"]) == 1
