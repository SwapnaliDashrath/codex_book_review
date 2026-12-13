## Simplicity
- Prefer the simplest design that meets the requirement.
- Before you add a branch, flag or layer for a new case, check whether an existing path can absorb it. Say which path you checked.
- When the tests pass, list what we could remove and still pass every test.

## Boundaries (and why)
- Rate limiting lives only in app/limiter.py. One path, Redis, for every deployment: a single instance is just one Redis client. Do not add an in-memory path; it doubles what we must test.
