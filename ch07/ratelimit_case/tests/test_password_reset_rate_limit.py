from conftest import reset  # helper: posts creds to /password-reset

def test_password_reset_rate_limit():
    # a normal user hits the endpoint six times
    creds = {"username": "alice", "ip": "1.2.3.4"}
    for _ in range(5):
        assert reset(creds).status_code == 200
    assert reset(creds).status_code == 429
