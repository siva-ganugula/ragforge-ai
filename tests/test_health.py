from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_db_ok(monkeypatch):
    monkeypatch.setattr("app.api.health.check_database", lambda: True)
    response = client.get("/api/v1/health/db")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_db_down(monkeypatch):
    monkeypatch.setattr("app.api.health.check_database", lambda: False)
    response = client.get("/api/v1/health/db")
    assert response.status_code == 503

def test_health_opensearch_ok(monkeypatch):
    monkeypatch.setattr("app.api.health.check_opensearch", lambda: True)
    response = client.get("/api/v1/health/opensearch")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "opensearch": "ok"}


def test_health_opensearch_down(monkeypatch):
    monkeypatch.setattr("app.api.health.check_opensearch", lambda: False)
    response = client.get("/api/v1/health/opensearch")
    assert response.status_code == 503