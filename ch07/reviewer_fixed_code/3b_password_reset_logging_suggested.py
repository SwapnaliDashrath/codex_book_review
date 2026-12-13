# Same feature after the security pass: log who and when, never the token or the raw email.
import hashlib, logging
from fastapi import APIRouter, Request
from app.reset import ResetRequest, attempt_reset

logger = logging.getLogger("auth")
router = APIRouter()

def user_ref(username: str) -> str:
    return hashlib.sha256(username.lower().encode()).hexdigest()[:12]

@router.post("/password-reset")
async def password_reset(request: Request, body: ResetRequest):
    result = await attempt_reset(body)
    if not result.ok:
        logger.info("failed reset: user_ref=%s", user_ref(body.username))
    return result
