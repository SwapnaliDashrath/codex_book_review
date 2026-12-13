# Runs the reviewer-fixed Chapter 3 limiter block inside the Chapter 2 project (which provides app/config.py)
import asyncio, pathlib
exec(pathlib.Path(__file__).with_name("limiter_snippet.py").read_text())
from app import limiter as ch2
k = _key("10.0.0.7", "alice")
print("Ch3 snippet key :", k)
print("Ch2 limiter key :", ch2._key("10.0.0.7", "alice"))
print("Same key format :", k == ch2._key("10.0.0.7", "alice"))
async def round_trip():
    await redis.set(k, 3); v = await redis.get(k); await redis.delete(k); await redis.aclose(); return v
print("Redis set/get   :", round_trip.__name__, "->", asyncio.run(round_trip()))
