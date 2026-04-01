import pytest
import requests 
from ai_agents.failure_analyzer import analyze_failure

BASE_URL = "http://127.0.0.1:8000"

@pytest.fixture
def auth_token():
    response = requests.post(
        f"{BASE_URL}/login",
        data={
            "username": "admin",
            "password": "password123"
        }
    )

    assert response.status_code == 200, "Login failed"

    return response.json()["access_token"]

@pytest.fixture
def headers(auth_token):
    return{
        "Authorization": f"Bearer {auth_token}"
    }

def pytest_exception_interact(node, call, report):
    if report.failed:
        error_msg = str(report.longrepr)
        
        try:
            analysis = analyze_failure(error_msg)
            print("\n AI Failure Analysis:\n")
            print(analysis)
        except Exception as e:
            print("AI analysis failed:", e)