# The plausible version an agent writes: Redis counter keyed on ip:username, 5 per 15 minutes.
import os, redis
r = redis.Redis.from_url(os.environ.get("REDIS_URL", "redis://localhost:6379/0"))
LIMIT, WINDOW = 5, 900

class LimiterDown(Exception):
    pass

def allow(username: str, ip: str) -> bool:
    key = f"reset:{ip}:{username}"
    n = r.incr(key)            # if Redis is down this raises redis.ConnectionError
    if n == 1:
        r.expire(key, WINDOW)
    return n <= LIMIT
