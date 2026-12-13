from fastapi.testclient import TestClient
from app.main import app
 
client = TestClient(app)
 
def test_malformed_request_returns_422_not_500():
    resp = client.post("/login", json={"username": "alice"})  # no password
    assert resp.status_code == 422
    assert resp.json()["error"] == "invalid_request"
 
def test_sixth_failed_attempt_is_blocked():
    creds = {"username": "alice", "password": "wrong"}
    for _ in range(5):
        assert client.post("/login", json=creds).status_code == 401
    blocked = client.post("/login", json=creds)
    assert blocked.status_code == 429
    assert "Retry-After" in blocked.headers
 
def test_successful_login_does_not_count_against_limit():
    good = {"username": "bob", "password": "correct-password"}
    for _ in range(10):
        assert client.post("/login", json=good).status_code == 200
