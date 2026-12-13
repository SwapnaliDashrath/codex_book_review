# Chapter 6: Task Design and Daily Workflow

- `reviewer_fixed_code/password_reset.py`: the chapter's password reset route with my fixes.
- `repo_reset/`: a small app and tests to run it in.

Run with Redis on localhost:6379:

```bash
cp reviewer_fixed_code/password_reset.py repo_reset/app/routes/
cd repo_reset
python -m pytest -q tests/test_login_rate_limit.py tests/test_password_reset.py -k "not config and not login_failures_do_not"   # 8 pass
```

![Fixed code: tests pass](screenshots/fixed_code_tests_pass.png)
