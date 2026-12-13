# Chapter 11: Taste, Simplicity & Invisible Architecture

Two limiter designs that pass the same tests:

- `limiter_one_path/`: one code path (Redis). Its `AGENTS.md` holds my suggested simplicity rules.
- `limiter_two_paths/`: an in-memory path and a Redis path, switched by `MULTI_INSTANCE`. More code, same tests.

Run with Redis on localhost:6379:

```bash
cd limiter_one_path && python -m pytest -q tests
cd ../limiter_two_paths && python -m pytest -q tests && MULTI_INSTANCE=true python -m pytest -q tests
```

![Two designs, same tests](screenshots/two_designs_same_tests.png)
