import os, psycopg, pytest

DSN = os.environ.get("PG_DSN", "host=/tmp/pg10 port=5433 dbname=postgres")


def connect(role, user_id=None):
    conn = psycopg.connect(f"{DSN} user={role}", autocommit=True)
    if user_id:
        conn.execute("select set_config('app.user_id', %s, false)", (user_id,))
    return conn


@pytest.fixture
def as_user():
    conns = []
    def _make(user_id, role="app_backend"):
        c = connect(role, user_id); conns.append(c); return c
    yield _make
    for c in conns: c.close()
