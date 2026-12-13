import os
import jwt
SECRET = os.environ["RESET_TOKEN_SECRET"]  # never hard-code the signing key
def parse_reset_token(token: str) -> dict:
    return jwt.decode(token, SECRET, algorithms=["HS256"],
                      options={"require": ["exp", "sub"]})
