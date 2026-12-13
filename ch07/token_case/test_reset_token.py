import os, time
os.environ.setdefault("RESET_TOKEN_SECRET", "test-secret-" + "x" * 52)
import jwt, pytest
from reset_token import SECRET, parse_reset_token

def make(payload, alg="HS256"):
    return jwt.encode(payload, SECRET, algorithm=alg)

def test_valid_token_is_accepted():
    tok = make({"sub": "alice", "exp": int(time.time()) + 900})
    assert parse_reset_token(tok)["sub"] == "alice"

def test_other_algorithm_is_rejected():
    tok = make({"sub": "alice", "exp": int(time.time()) + 900}, alg="HS512")
    with pytest.raises(jwt.InvalidAlgorithmError):
        parse_reset_token(tok)

def test_expired_token_is_rejected():
    tok = make({"sub": "alice", "exp": int(time.time()) - 1})
    with pytest.raises(jwt.ExpiredSignatureError):
        parse_reset_token(tok)

def test_token_without_expiry_is_rejected():
    tok = make({"sub": "alice"})          # a reset token that would never expire
    with pytest.raises(jwt.MissingRequiredClaimError):
        parse_reset_token(tok)
