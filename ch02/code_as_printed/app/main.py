# app/main.py 
from fastapi import FastAPI, Request, HTTPException 
from pydantic import BaseModel 
from app import limiter 
from app.auth import authenticate app = FastAPI() 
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
                    headers={"Retry-After": str(retry_after)}, ) 

           user = await authenticate(body.username, body.password) 
           if user is None: 
                       await limiter.record_failure(ip, body.username) 
                       raise HTTPException(status_code=401, detail="Invalid credentials") 
await limiter.reset(ip, body.username) 
return {"status": "ok", "user": user.public_dict()}
