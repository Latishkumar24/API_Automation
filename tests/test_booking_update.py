import pytest
from src.test_data import valid_booking_payload

@pytest.mark.booking
@pytest.mark.regression
def test_full_update_booking(booking_service, created_booking, auth_token):
    updated = valid_booking_payload()
    updated["firstname"] = "UpdatedQA"
    response = booking_service.update_booking(created_booking["id"], updated, auth_token)
    assert response.status_code == 200
    assert response.json()["firstname"] == "UpdatedQA"
    verify = booking_service.get_booking(created_booking["id"])
    assert verify.status_code == 200
    assert verify.json()["firstname"] == "UpdatedQA"

@pytest.mark.booking
@pytest.mark.regression
def test_partial_update_booking(booking_service, created_booking, auth_token):
    response = booking_service.partial_update_booking(
        created_booking["id"], {"firstname": "PatchQA"}, auth_token)
    assert response.status_code == 200
    assert response.json()["firstname"] == "PatchQA"
    verify = booking_service.get_booking(created_booking["id"])
    assert verify.json()["firstname"] == "PatchQA"

@pytest.mark.booking
@pytest.mark.negative
def test_update_booking_without_valid_token(booking_service, created_booking):
    response = booking_service.update_booking(
        created_booking["id"], created_booking["payload"], "invalid-token")
    assert response.status_code in (401, 403)
