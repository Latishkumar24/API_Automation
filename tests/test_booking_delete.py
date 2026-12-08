import pytest

@pytest.mark.booking
@pytest.mark.regression
def test_delete_booking_and_verify(booking_service, created_booking, auth_token):
    response = booking_service.delete_booking(created_booking["id"], auth_token)
    assert response.status_code == 201
    verify = booking_service.get_booking(created_booking["id"])
    assert verify.status_code == 404
