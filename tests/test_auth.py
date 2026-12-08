import pytest

@pytest.mark.auth
@pytest.mark.smoke
def test_authentication_with_valid_credentials(booking_service):
    response = booking_service.create_token()
    assert response.status_code == 200
    assert isinstance(response.json().get("token"), str)
    assert response.json()["token"]

@pytest.mark.auth
@pytest.mark.negative
def test_authentication_with_invalid_credentials(booking_service):
    response = booking_service.create_token("invalid_user", "wrong_password")
    assert response.status_code == 200
    body = response.json()
    assert not body.get("token")
    assert "reason" in body
