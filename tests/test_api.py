import pytest
from fastapi.testclient import TestClient

from app.main import app, store


@pytest.fixture(autouse=True)
def clean_store():
    store.reset()
    yield
    store.reset()


def test_health():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_rejects_bad_phone():
    client = TestClient(app)
    response = client.post(
        "/calls",
        json={"subscriber_id": 1, "phone": "12345", "status": "queued"},
    )
    assert response.status_code == 422
    assert client.get("/calls").json() == []


def test_rejects_unknown_subscriber():
    client = TestClient(app)
    response = client.post(
        "/calls",
        json={"subscriber_id": 99, "phone": "+12025550123", "status": "queued"},
    )
    assert response.status_code == 404


def test_accepts_a_call():
    client = TestClient(app)
    response = client.post(
        "/calls",
        json={"subscriber_id": 1, "phone": "+12025550123", "status": "answered"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["status"] == "answered"
    assert client.get("/calls").json() == [body]
