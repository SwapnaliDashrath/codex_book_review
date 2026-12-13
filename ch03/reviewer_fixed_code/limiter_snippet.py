# app/limiter.py  (the code, months later)
from redis.asyncio import Redis
from app.config import settings
redis = Redis.from_url(settings.REDIS_URL, decode_responses=True)
def _key(ip: str, username: str) -> str:
    return f"login_attempts:{ip}:{username}"
