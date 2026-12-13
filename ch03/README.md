# Chapter 3: Context at Scale

- `reviewer_fixed_code/limiter_snippet.py`: the chapter's limiter block with my fixes.
- `reviewer_fixed_code/conventions_new.md`: the updated conventions file with my fixes.
- `reviewer_fixed_code/run_snippet.py`: runs the snippet and checks its Redis key matches Chapter 2.

Run with Redis on localhost:6379. It uses `app/config.py` from Chapter 2:

```bash
cd ../ch02/reviewer_fixed_code
PYTHONPATH=. python ../../ch03/reviewer_fixed_code/run_snippet.py
```

![Fixed snippet runs](screenshots/fixed_snippet_runs.png)
