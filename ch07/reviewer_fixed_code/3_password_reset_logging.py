import logging
from fastapi import APIRouter, Request
from app.reset import ResetRequest, attempt_reset

logger = logging.getLogger("auth")
router = APIRouter()

@router.post("/password-reset")
async def password_reset(request: Request, body: ResetRequest):
    result = await attempt_reset(body)
    if not result.ok:
        logger.info(f"failed reset: {body}")
    return result
