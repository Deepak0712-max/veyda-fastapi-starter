
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "running"
    assert data["version"] == "0.1.0"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == "VEYDA FastAPI Starter Kit"


def test_system_info():
    response = client.get("/system/info")

    assert response.status_code == 200

    data = response.json()

    assert data["application"] == "VEYDA FastAPI Starter Kit"
    assert data["framework"] == "FastAPI"
    assert data["version"] == "0.1.0"
    assert "timestamp" in data
