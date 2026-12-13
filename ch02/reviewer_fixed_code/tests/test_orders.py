import importlib, sys
import pytest
from fastapi.testclient import TestClient
from app import limiter
from app.config import settings


def _client(module):
    import app.main as m
    m.app.router.routes = [r for r in m.app.router.routes if getattr(r, "path", "") != "/orders"]
    sys.modules.pop(module, None)
    importlib.import_module(module)
    return m.app


def test_orders_no_context_runs(monkeypatch):
    app = _client("orders_nocontext")
    with TestClient(app) as c:
        codes = [c.post("/orders", json={"user_id": 1, "item": "x"}).status_code for _ in range(101)]
    assert codes[:100] == [200] * 100 and codes[100] == 429


def test_orders_with_context_limits_per_user(monkeypatch):
    monkeypatch.setattr(settings, "ACTION_RATE_LIMIT_MAX", 3)
    app = _client("orders_context")
    with TestClient(app) as c:
        c.portal.call(limiter.redis.flushdb)
        h = {"x-user": "alice"}
        codes = [c.post("/orders", json={"user_id": 999, "item": "x"}, headers=h).status_code for _ in range(4)]
        assert codes == [200, 200, 200, 429]
        assert "Retry-After" in c.post("/orders", json={"user_id": 1, "item": "x"}, headers=h).headers
        # user id in the body is ignored; bob has his own counter
        assert c.post("/orders", json={"user_id": 1, "item": "x"}, headers={"x-user": "bob"}).status_code == 200
