import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import limiter


@pytest.fixture
def client():
    # one event loop for the whole test, and a clean Redis each time
    with TestClient(app) as c:
        c.portal.call(limiter.redis.flushdb)
        yield c


def test_malformed_request_returns_422_not_500(client):
    resp = client.post("/login", json={"username": "alice"})  # no password
    assert resp.status_code == 422
    assert resp.json()["error"] == "invalid_request"


def test_sixth_failed_attempt_is_blocked(client):
    creds = {"username": "alice", "password": "wrong"}
    for _ in range(5):
        assert client.post("/login", json=creds).status_code == 401
    blocked = client.post("/login", json=creds)
    assert blocked.status_code == 429
    assert "Retry-After" in blocked.headers


def test_successful_login_does_not_count_against_limit(client):
    good = {"username": "bob", "password": "correct-password"}
    for _ in range(10):
        assert client.post("/login", json=good).status_code == 200


# --- reviewer additions: criteria 2 (reset) and 4 were not covered in the chapter ---
def test_success_resets_the_counter(client):
    bad = {"username": "alice", "password": "wrong"}
    for _ in range(4):
        assert client.post("/login", json=bad).status_code == 401
    assert client.post("/login", json={"username": "alice", "password": "right-password"}).status_code == 200
    for _ in range(5):
        assert client.post("/login", json=bad).status_code == 401   # counter started again


def test_two_usernames_same_ip_have_independent_counters(client):
    for _ in range(5):
        client.post("/login", json={"username": "alice", "password": "wrong"})
    assert client.post("/login", json={"username": "alice", "password": "wrong"}).status_code == 429
    assert client.post("/login", json={"username": "bob", "password": "wrong"}).status_code == 401
