# what you get with no context — invented from scratch
from collections import defaultdict
import time
from fastapi import Request, HTTPException
from app.main import app, OrderRequest

user_requests = defaultdict(list)

@app.post("/orders")
async def create_order(request: Request, body: OrderRequest):
    uid = body.user_id
    now = time.time()
    user_requests[uid] = [t for t in user_requests[uid] if now - t < 60]
    if len(user_requests[uid]) >= 100:
        raise HTTPException(status_code=429, detail="Too many requests")
    user_requests[uid].append(now)
    # ... create the order ...
    return {"status": "created"}
