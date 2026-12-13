# Chapter 2 code test evidence (B40031)

Tested 25 to 29 Nov 2026: Python 3.13.18, FastAPI 0.165.0, redis-py 8.2.0, Redis server 7.0.15, Linux.

All chapter code runs with the reviewer changes, which are shown in blue bold inside the code blocks of B40031_02_TR_Comments.docx. The code was copied back out of that document and run again: 7 of 7 tests pass, twice in a row.

| Screenshot | What it shows |
|---|---|
| 3_fixed_tests.png | Login rate limiter with the changes: 5 tests pass, and pass again on a second run. |
| 7_orders_examples.png | Both orders examples (no context, with context) with the changes: both pass. |
| 4_first_version_vs_criteria.png | The chapter's first (instruction-only) version run against the same 5 tests: all 5 fail, as the chapter argues. |
| 5_multi_instance.png | Two running instances. Redis version blocks the 6th failed login; in-memory version never blocks. Confirms the chapter's claim. |
| 6_blocked_user_correct_password.png | A blocked user with the correct password gets 429. Spec criterion 2 says this never happens. |
| 1_as_printed_syntax.png, 2_as_printed_tests.png | Before the changes (kept for the record only). |

Folders: code_fixed_by_reviewer (the working code; app/auth.py is a reviewer stub, as the chapter never shows it), code_as_printed (exact copy from the chapter), code_first_version_harness.

To rerun: start Redis (e.g. `docker run -p 6379:6379 redis`), then in code_fixed_by_reviewer: `pip install -r requirements.txt && PYTHONPATH=. pytest -v`.
