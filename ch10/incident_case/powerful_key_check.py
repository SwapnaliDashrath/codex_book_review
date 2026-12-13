"""Does the policy protect queries that still run with the powerful key?"""
import psycopg
import os
DSN = os.environ.get("PG_DSN", "host=/tmp/pg10 port=5433 dbname=postgres")

def count(role, label):
    with psycopg.connect(f"{DSN} user={role}") as c:
        c.execute("select set_config('app.user_id','alice',false)")
        n = c.execute("select count(*) from videos").fetchone()[0]
        print(f"{label:<55} rows visible: {n} of 3")

count("app_backend",  "app_backend (normal role, policy applies)")
count("backend_owner", "backend_owner (table owner = powerful key)")
count("postgres",      "postgres (superuser)")
