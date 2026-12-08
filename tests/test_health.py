import pytest

@pytest.mark.smoke
def test_api_health(api_client):
    response = api_client.get("/ping")
    assert response.status_code == 201
