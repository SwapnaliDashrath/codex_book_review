# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from app import limiter
from app.auth import authenticate

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    # drop pooled connections so they are not reused on a closed event loop
    await limiter.redis.connection_pool.disconnect()

app = FastAPI(lifespan=lifespan)

@app.exception_handler(RequestValidationError)
async def invalid_request(request: Request, exc: RequestValidationError):
    # spec: malformed request -> 422 {"error": "invalid_request", "detail": ...}
    return JSONResponse(status_code=422,
                        content={"error": "invalid_request", "detail": exc.errors()})

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
async def login(request: Request, body: LoginRequest):
    ip = request.client.host
    blocked, retry_after = await limiter.is_blocked(ip, body.username)
    if blocked:
        raise HTTPException(
            status_code=429,
            detail="Too many failed attempts. Try again later.",
            headers={"Retry-After": str(retry_after)},
        )
    user = await authenticate(body.username, body.password)
    if user is None:
        await limiter.record_failure(ip, body.username)
        raise HTTPException(status_code=401, detail="Invalid credentials")
    await limiter.reset(ip, body.username)
    return {"status": "ok", "user": user.public_dict()}


class OrderRequest(BaseModel):  # reviewer stub for the orders examples
    user_id: int
    item: str


# Chapter 6 wiring (not printed in the chapter): mount the password-reset router
from app.routes.password_reset import router as password_reset_router
app.include_router(password_reset_router)
