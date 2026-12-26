from fastapi.testclient import TestClient

from src.backend.main import app


client = TestClient(app)


def test_health_endpoint():

    response = client.get(
        "/api/v1/health"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert "service" in data
    assert "version" in data


def test_liveness_endpoint():

    response = client.get(
        "/api/v1/live"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "alive"


def test_system_info():

    response = client.get(
        "/api/v1/system/info"
    )

    assert response.status_code == 200

    data = response.json()

    assert "application" in data
    assert "version" in data
    assert "environment" in data