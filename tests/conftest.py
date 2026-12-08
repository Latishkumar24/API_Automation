import logging
import pytest
from config.settings import BASE_URL
from src.api_client import APIClient
from src.booking_service import BookingService
from src.test_data import valid_booking_payload

@pytest.fixture(scope="session")
def api_client():
    client = APIClient(BASE_URL)
    yield client
    client.close()

@pytest.fixture(scope="session")
def booking_service(api_client):
    return BookingService(api_client)

@pytest.fixture
def auth_token(booking_service):
    response = booking_service.create_token()
    assert response.status_code == 200, f"Authentication failed: {response.text}"
    token = response.json().get("token")
    assert token, f"Token missing: {response.text}"
    return token

@pytest.fixture
def created_booking(booking_service):
    response = booking_service.create_booking(valid_booking_payload())
    assert response.status_code == 200, f"Create failed: {response.text}"
    booking_id = response.json().get("bookingid")
    assert booking_id is not None, f"bookingid missing: {response.text}"
    yield {"id": booking_id, "payload": response.json()}
    try:
        token_response = booking_service.create_token()
        token = token_response.json().get("token")
        if token:
            booking_service.delete_booking(booking_id, token)
    except Exception:
        logging.exception("Cleanup failed for booking ID %s", booking_id)
