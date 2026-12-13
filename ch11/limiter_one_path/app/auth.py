# app/auth.py  (NOT in the chapter: reviewer stub so the code can run)
from dataclasses import dataclass

@dataclass
class User:
    id: int
    username: str
    def public_dict(self):
        return {"id": self.id, "username": self.username}

_USERS = {"alice": ("right-password", 1), "bob": ("correct-password", 2)}

async def authenticate(username: str, password: str):
    rec = _USERS.get(username)
    if rec and rec[0] == password:
        return User(id=rec[1], username=username)
    return None


# reviewer stub: the orders example uses current_user from the auth layer
from fastapi import Header, HTTPException

async def current_user(x_user: str = Header()):
    rec = _USERS.get(x_user)
    if rec is None:
        raise HTTPException(status_code=401, detail="Not signed in")
    return User(id=rec[1], username=x_user)
