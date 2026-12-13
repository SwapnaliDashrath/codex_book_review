# what you get with context — reuses what already exists
from fastapi import Depends, HTTPException
from app import limiter
from app.auth import current_user
from app.main import app, OrderRequest

@app.post("/orders")
async def create_order(body: OrderRequest, user = Depends(current_user)):
    blocked, retry_after = await limiter.is_blocked_action(
        user.id, action="create_order",
    )
    if blocked:
        raise HTTPException(
            status_code=429,
            detail="Too many orders. Slow down.",
            headers={"Retry-After": str(retry_after)},
        )
    # ... create the order ...
    await limiter.record_action(user.id, action="create_order")
    return {"status": "created"}
