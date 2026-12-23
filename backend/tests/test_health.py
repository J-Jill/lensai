from fastapi.testclient import TestClient
from lensai_backend import main

client = TestClient(main.app)


def test_health_ok_when_database_is_up(monkeypatch):
    monkeypatch.setattr(main, "check_database", lambda: True)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_degraded_when_database_is_down(monkeypatch):
    monkeypatch.setattr(main, "check_database", lambda: False)

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "degraded", "database": "unavailable"}
