from fastapi import FastAPI, Request, HTTPException
from collections import defaultdict
import time
 
app = FastAPI()
attempts = defaultdict(list)
 
@app.post("/login")
async def login(request: Request):
    ip = request.client.host
    now = time.time()
    attempts[ip] = [t for t in attempts[ip] if now - t < 60]
    if len(attempts[ip]) >= 5:
        raise HTTPException(status_code=429, detail="Too many requests")
    attempts[ip].append(now)
    # ... authenticate the user ...
