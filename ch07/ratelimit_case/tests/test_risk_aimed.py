# The cases the chapter lists as untested (Figure 7.2 and 7.3), one test per risk.
import redis
from conftest import reset
from app import limiter

def test_two_users_one_ip_do_not_block_each_other():
    for _ in range(5):
        assert reset({"username": "alice", "ip": "10.0.0.1"}).status_code == 200
    assert reset({"username": "bob", "ip": "10.0.0.1"}).status_code == 200

def test_same_user_from_many_ips_is_still_limited():
    codes = [reset({"username": "alice", "ip": f"10.0.0.{i}"}).status_code for i in range(10)]
    assert 429 in codes, f"10 attempts on one account from 10 IPs, none blocked: {codes}"

def test_redis_down_fails_closed_not_500(monkeypatch):
    def down(*a, **k):
        raise redis.ConnectionError("Redis is down")
    monkeypatch.setattr(limiter.r, "incr", down)
    assert reset({"username": "alice", "ip": "1.2.3.4"}).status_code == 503
