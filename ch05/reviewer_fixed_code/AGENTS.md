# AGENTS.md

## Rate limiting
- Use the shared Redis-backed limiter in app/limiter.py. Never write a new
  in-memory counter.
- Key limits on (IP + username) together, never IP alone.
- Limits come from config, never hardcoded.

## Architecture
- Never call the database directly from a route handler. Always go through
  the service layer in app/services/.
- Route handlers stay thin: parse the request, call a service, return the
  response. No business logic in the route.

## Testing
- Run the full suite with: python -m pytest -q
- Every new endpoint needs a test in tests/, following the pattern in
  tests/test_login_rate_limit.py.
- Never mark a test as skipped to make the suite pass.

## Never do these
- Never commit secrets, .env files, or credentials.
- Never run migrations against a database directly. Generate the migration
  file and stop; a human runs it.
- Never modify files under infra/ without being explicitly asked.
