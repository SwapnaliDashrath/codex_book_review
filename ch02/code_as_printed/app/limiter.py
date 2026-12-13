# app/limiter.py 
from redis.asyncio import Redis 
from app.config import settings 
redis = Redis.from_url(settings.REDIS_URL, decode_responses=True) 

def _key(ip: str, username: str) -> str: 
         return f"login_attempts:{ip}:{username}" 
async def is_blocked(ip: str, username: str) -> tuple[bool, int]: 
         key = _key(ip, username) 
         count = await redis.get(key) 
         if count is not None and int(count) >=settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS: 
               retry_after = await redis.ttl(key) 
               return True, max(retry_after, 0) return False, 0 

async def record_failure(ip: str, username: str) -> None: 
           key = _key(ip, username) 
           count = await redis.incr(key) 
           if count == 1: # first failure starts the window 
                 await redis.expire(key, settings.LOGIN_RATE_LIMIT_WINDOW_SECONDS) 

async def reset(ip: str, username: str) -> None: 
            await redis.delete(_key(ip, username))
