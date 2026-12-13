from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from app.limiter import LimiterDown, allow

app = FastAPI()

class ResetRequest(BaseModel):
    username: str
    ip: str

@app.post("/password-reset")
def password_reset(body: ResetRequest):
    try:
        if not allow(body.username, body.ip):
            return JSONResponse({"detail": "too many attempts"}, status_code=429)
    except LimiterDown:
        return JSONResponse({"detail": "try again later"}, status_code=503)
    return {"detail": "if the account exists, an email was sent"}
