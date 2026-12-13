# As printed, with the reviewer fixes: SECRET defined, unused datetime import removed.
import os
import jwt
SECRET = os.environ["RESET_TOKEN_SECRET"]

def parse_reset_token(token: str) -> dict:
    return jwt.decode(token, SECRET, algorithms="HS256")
