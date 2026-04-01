import requests

BASE_URL = "http://127.0.0.1:8000"

def test_get_devices_authorized(headers):
    response = requests.get(
        f"{BASE_URL}/devices",
        headers=headers
    )
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_devices_unauthorized():
    response = requests.get(f"{BASE_URL}/devices")
    
    assert response.status_code == 401


def test_get_devices_invalid_token():
    response = requests.get(
        f"{BASE_URL}/devices",
        headers={"Authorization": "Bearer invalidtoken"}
    )
    
    assert response.status_code == 401