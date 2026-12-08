import pytest
from src.test_data import valid_booking_payload

@pytest.mark.booking
@pytest.mark.regression
def test_create_booking_with_valid_payload(booking_service):
    payload = valid_booking_payload()
    response = booking_service.create_booking(payload)
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body.get("bookingid"), int)
    assert body["booking"]["firstname"] == payload["firstname"]
    assert body["booking"]["lastname"] == payload["lastname"]
    assert body["booking"]["totalprice"] == payload["totalprice"]
    token = booking_service.create_token().json()["token"]
    delete_response = booking_service.delete_booking(body["bookingid"], token)
    assert delete_response.status_code == 201

@pytest.mark.booking
@pytest.mark.negative
def test_create_booking_with_empty_object(api_client):
    response = api_client.post("/booking", json={})
    # Capture the demo API's current validation behavior.
    assert response.status_code in (400, 500)
