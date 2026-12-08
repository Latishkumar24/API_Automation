import pytest

@pytest.mark.booking
@pytest.mark.smoke
def test_get_all_booking_ids(api_client):
    response = api_client.get("/booking")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    if response.json():
        assert "bookingid" in response.json()[0]

@pytest.mark.booking
def test_get_booking_by_valid_id(booking_service, created_booking):
    response = booking_service.get_booking(created_booking["id"])
    assert response.status_code == 200
    body = response.json()
    assert body["firstname"] == created_booking["payload"]["firstname"]
    assert body["lastname"] == "Automation"
    assert isinstance(body["totalprice"], int)
    assert isinstance(body["depositpaid"], bool)
    assert "checkin" in body["bookingdates"]
    assert "checkout" in body["bookingdates"]

@pytest.mark.booking
@pytest.mark.negative
def test_get_booking_with_nonexistent_id(booking_service):
    response = booking_service.get_booking(999999999)
    assert response.status_code == 404
