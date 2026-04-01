import requests

BASE_URL = "http://127.0.0.1:8000"

def test_login_success():
    response = requests.post(
        f"{BASE_URL}/login",
        data={
            "username": "admin",
            "password": "password123"
        }
    )
    
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_invalid_password():
    response = requests.post(
        f"{BASE_URL}/login",
        data={
            "username": "admin",
            "password": "wrongpassword"
        }
    )
    
    assert response.status_code == 401


def test_login_invalid_user():
    response = requests.post(
        f"{BASE_URL}/login",
        data={
            "username": "wronguser",
            "password": "password123"
        }
    )
    
    assert response.status_code == 401