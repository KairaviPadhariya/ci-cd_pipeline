
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "My first CI/CD project"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "unhealthy"
    }


def test_info():
    response = client.get("/info")

    assert response.status_code == 200
    assert response.json()["application"] == "Mini DevOps Lab"
    assert response.json()["version"] == "2.0.0"
