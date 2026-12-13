# Chapter 2: Specifications and Context

- `reviewer_fixed_code/`: the chapter's FastAPI login rate limiter (Redis) with my fixes, the orders examples (`orders_context.py`, `orders_nocontext.py`) and 7 tests.
- `first_version_harness/`: the chapter's first, instruction-only version, run against the same 5 login tests.

Run with Redis on localhost:6379:

```bash
cd reviewer_fixed_code
PYTHONPATH=. python -m pytest -v        # 7 pass

cd ../first_version_harness
PYTHONPATH=. python -m pytest -q        # 5 fail: the first version misses every criterion
```

![Fixed code: tests pass](screenshots/fixed_code_tests_pass.png)
![First version fails the same tests](screenshots/first_version_harness_fails.png)
