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
    # ... authenticate the user ...  (reviewer stub below)
    body = await request.json()
    from app.auth import authenticate
    user = await authenticate(body.get("username"), body.get("password"))
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"status": "ok", "user": user.public_dict()}
