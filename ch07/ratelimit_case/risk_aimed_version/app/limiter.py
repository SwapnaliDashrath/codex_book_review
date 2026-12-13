# After risk-aimed tests: also a per-username counter (stops IP rotation), and fail closed if Redis is down.
import os, redis
r = redis.Redis.from_url(os.environ.get("REDIS_URL", "redis://localhost:6379/0"),
                         socket_connect_timeout=1)
LIMIT, WINDOW = 5, 900

class LimiterDown(Exception):
    pass

def _hit(key: str) -> int:
    n = r.incr(key)
    if n == 1:
        r.expire(key, WINDOW)
    return n

def allow(username: str, ip: str) -> bool:
    try:
        per_pair = _hit(f"reset:{ip}:{username}")
        per_user = _hit(f"reset:user:{username}")
    except redis.RedisError as e:
        raise LimiterDown from e
    return per_pair <= LIMIT and per_user <= LIMIT
