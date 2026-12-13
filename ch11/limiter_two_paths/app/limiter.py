# Two paths: an in-memory path for one instance, a Redis path for many.
import time
from redis.asyncio import Redis
from app.config import settings

redis = Redis.from_url(settings.REDIS_URL, decode_responses=True)
_memory: dict[str, tuple[int, float]] = {}   # key -> (count, window end)

# ---- single-instance path ----
def _mem_key(ip: str, username: str) -> str:
    return f"{ip}:{username}"

def _mem_is_blocked(ip, username):
    count, until = _memory.get(_mem_key(ip, username), (0, 0.0))
    if time.time() >= until:
        return False, 0
    if count >= settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS:
        return True, int(until - time.time())
    return False, 0

def _mem_record_failure(ip, username):
    key = _mem_key(ip, username)
    count, until = _memory.get(key, (0, 0.0))
    if time.time() >= until:
        count, until = 0, time.time() + settings.LOGIN_RATE_LIMIT_WINDOW_SECONDS
    _memory[key] = (count + 1, until)

def _mem_reset(ip, username):
    _memory.pop(_mem_key(ip, username), None)

# ---- multi-instance path ----
def _redis_key(ip: str, username: str) -> str:
    return f"login_attempts:{ip}:{username}"

async def _redis_is_blocked(ip, username):
    key = _redis_key(ip, username)
    count = await redis.get(key)
    if count is not None and int(count) >= settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS:
        return True, max(await redis.ttl(key), 0)
    return False, 0

async def _redis_record_failure(ip, username):
    key = _redis_key(ip, username)
    if await redis.incr(key) == 1:
        await redis.expire(key, settings.LOGIN_RATE_LIMIT_WINDOW_SECONDS)

async def _redis_reset(ip, username):
    await redis.delete(_redis_key(ip, username))

# ---- public functions pick a path ----
async def is_blocked(ip: str, username: str) -> tuple[bool, int]:
    if settings.MULTI_INSTANCE:
        return await _redis_is_blocked(ip, username)
    return _mem_is_blocked(ip, username)

async def record_failure(ip: str, username: str) -> None:
    if settings.MULTI_INSTANCE:
        await _redis_record_failure(ip, username)
    else:
        _mem_record_failure(ip, username)

async def reset(ip: str, username: str) -> None:
    if settings.MULTI_INSTANCE:
        await _redis_reset(ip, username)
    else:
        _mem_reset(ip, username)

async def clear_all() -> None:  # test helper
    _memory.clear()
    await redis.flushdb()
