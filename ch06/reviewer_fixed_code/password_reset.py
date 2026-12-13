# app/routes/password_reset.py
from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel
from app import limiter

class ResetRequest(BaseModel):
    username: str

router = APIRouter()
@router.post("/password-reset")
async def password_reset(request: Request, body: ResetRequest):
    ip = request.client.host
    blocked, retry_after = await limiter.is_blocked(ip, body.username)
    if blocked:
        raise HTTPException(
            status_code=429,
            detail="Too many attempts.",
            headers={"Retry-After": str(retry_after)},
        )
    await limiter.record_failure(ip, body.username)  # count this request
    # ... send reset email ...
