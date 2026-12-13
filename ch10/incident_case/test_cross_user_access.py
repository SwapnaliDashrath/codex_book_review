"""Standing cross-user-access test (the chapter's 'encode the lesson' step)."""
import psycopg, pytest


def titles(conn, sql="select title from videos order by id", args=()):
    return [r[0] for r in conn.execute(sql, args).fetchall()]


def test_query_that_forgets_the_filter_sees_only_own_rows(as_user):
    # no WHERE owner_id = ... : the 'forgotten filter'
    assert titles(as_user("alice")) == ["Alice demo", "Alice launch"]


def test_no_user_context_returns_nothing(as_user):
    assert titles(as_user(None)) == []


def test_cannot_read_another_users_row_by_id(as_user):
    assert titles(as_user("alice"), "select title from videos where id = 3") == []


def test_cannot_change_another_users_row(as_user):
    cur = as_user("alice").execute("update videos set title='hacked' where id = 3")
    assert cur.rowcount == 0


def test_cannot_write_a_row_for_another_user(as_user):
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        as_user("alice").execute("insert into videos values (9, 'bob', 'planted')")
