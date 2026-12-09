import requests

BASE_URL = "http://localhost:8080"


def test_homepage_status():
    response = requests.get(BASE_URL)
    assert response.status_code == 200


def test_homepage_content():
    response = requests.get(BASE_URL)
    assert "Hello from Docker!" in response.text


def test_health_endpoint_status():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200


def test_health_endpoint_response():
    response = requests.get(f"{BASE_URL}/health")
    assert response.text.strip() == "healthy"
