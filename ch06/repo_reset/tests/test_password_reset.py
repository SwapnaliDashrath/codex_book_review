# Chapter 6 brief, turned into tests (one test per line of the brief)
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import limiter
from app.config import settings


@pytest.fixture
def client():
    with TestClient(app) as c:
        c.portal.call(limiter.redis.flushdb)
        yield c


def reset(client, username="alice", ip_header=None):
    return client.post("/password-reset", json={"username": username})


def test_brief_5_requests_then_429_with_retry_after(client):
    for _ in range(5):
        assert reset(client).status_code == 200
    blocked = reset(client)
    assert blocked.status_code == 429
    assert 0 < int(blocked.headers["Retry-After"]) <= 15 * 60


def test_brief_keyed_on_ip_and_username(client):
    for _ in range(6):
        reset(client, "alice")
    assert reset(client, "bob").status_code == 200   # other user, same IP: not blocked


def test_brief_malformed_request_is_422(client):
    assert client.post("/password-reset", json={}).status_code == 422


def test_brief_limits_come_from_config(client, monkeypatch):
    assert hasattr(settings, "RESET_RATE_LIMIT_MAX_ATTEMPTS"), \
        "no password-reset limit in config: the endpoint uses the login defaults"
    monkeypatch.setattr(settings, "RESET_RATE_LIMIT_MAX_ATTEMPTS", 2)
    assert reset(client).status_code == 200
    assert reset(client).status_code == 200
    assert reset(client).status_code == 429


def test_login_failures_do_not_block_password_reset(client):
    for _ in range(5):
        client.post("/login", json={"username": "alice", "password": "wrong"})
    assert reset(client).status_code == 200, \
        "reset shares the login counter: a locked-out user cannot reset the password"
