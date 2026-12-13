import os, sys, pytest
sys.path.insert(0, os.environ["APP_DIR"])          # agent_version or risk_aimed_version
from fastapi.testclient import TestClient
from app.main import app
from app import limiter

client = TestClient(app, raise_server_exceptions=False)

def reset(creds):
    """Post one password-reset request with these credentials."""
    return client.post("/password-reset", json=creds)

@pytest.fixture(autouse=True)
def clean_redis():
    limiter.r.flushdb()
    yield
