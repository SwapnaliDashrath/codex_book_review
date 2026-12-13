## Testing
- Run the full suite with: python -m pytest -q
- Every new endpoint needs a test in tests/, following the pattern in
  tests/test_login_rate_limit.py.
- Never mark a test as skipped to make the suite pass.
