# Codex: The AI-Native Engineer's Handbook (B40031): technical review code and test evidence

This repo holds the code and test evidence from my technical review of the 13 chapters of *Codex: The AI-Native Engineer's Handbook* (Packt, B40031), done in November and December 2026.

For each chapter with code, I copied the code blocks out of the draft exactly as printed, ran them, fixed what did not run, and ran the fixed version again. Where the chapter made a claim that could be tested (for example "the in-memory limiter fails with two instances"), I wrote a small test for it. Each chapter folder keeps the code, the tests, the logs and a screenshot of each log.

The book manuscript and my commented copies of it are not included. They belong to Packt.

## Chapters

| Folder | Chapter | What is inside |
|---|---|---|
| [ch01](ch01) | The End of Coding as We Knew It | No code in the chapter. Note only. |
| [ch02](ch02) | Specifications and Context: The Engineer's New Raw Material | FastAPI login rate limiter with Redis: code as printed, fixed code, 7 tests, multi-instance check. |
| [ch03](ch03) | Context at Scale: Debt, Compression, and Knowledge Systems | Limiter snippet, conventions.md old and new, regression check, context drift check. |
| [ch04](ch04) | Inside Codex: The Harness, Security and Configuration | Codex `config.toml` profiles and `requirements.toml`, tested with the real Codex CLI. |
| [ch05](ch05) | Programming the Agent: AGENTS.md, MCP and the Tool Surface | AGENTS.md layering, size limit, a stand-in MCP server, MCP config checks. |
| [ch06](ch06) | Task Design and Daily Workflow | Password reset route: as printed vs fixed, review against the brief, parallel worktrees. |
| [ch07](ch07) | Verification, Failure, and Security: The Discipline of Trust | JWT reset token parser, rate limit test aimed at the risk, safe logging test. |
| [ch08](ch08) | Designing Systems with AI | Nested AGENTS.md, cache demo with two instances, notifier contract test. |
| [ch09](ch09) | Orchestration: From One Agent to a Software Team | Guarded agent loop (`guard.sh`), review gate with JSON schema, sub-agent config. |
| [ch10](ch10) | Real Engineering: Five Case Studies | Greenfield app, characterization test, shadow comparison, PostgreSQL row-level security incident. |
| [ch11](ch11) | Taste, Simplicity & Invisible Architecture | One-path vs two-path limiter, language plug-in seam, AGENTS.md simplicity rules. |
| [ch12](ch12) | Judgment Under Uncertainty | One-way door rules for Codex, sandbox check, reproducible evaluation. |
| [ch13](ch13) | Letters to an Engineer | No code. Script that checks facts, repeats and cross-references in the draft. |

## Folder layout

Most chapter folders use the same names:

- `README.md`: versions tested, what each screenshot shows, and how to rerun.
- `code_as_printed/`: code blocks copied exactly from the chapter.
- `code_fixed_by_reviewer/`: the same code with my fixes. These fixes are the blue bold changes in the commented chapter.
- `checks/`: helper scripts (show what Codex loads, render logs to PNG, and so on).
- `logs/`: the text output of each check. `logs/env.txt` lists the versions used.
- `screenshots/`: each log as an image.
- `run_checks.sh`: reruns every check for the chapter and rewrites `logs/` (Chapters 4, 6, 7, 10, 11, 12). Other chapters list the rerun steps in their README.
- Other folders are small test projects for one case each (for example `ch10/incident_case`).

## Running the checks

Tested on Linux with Python 3.13 and Codex CLI 0.172 to 0.175.

1. Install the Python packages: `pip install -r requirements.txt`
2. Install the Codex CLI: `npm i -g @openai/codex`. No API key is needed. The checks use `codex debug prompt-input`, `codex sandbox` and similar commands that do not call a model.
3. Start Redis on localhost:6379 (Chapters 2, 3, 5, 6, 7, 9, 11): `redis-server` or `docker run -p 6379:6379 redis`.
4. Chapter 10 also needs PostgreSQL 16. See `ch10/README.md`.
5. Run a chapter: `cd ch07 && ./run_checks.sh`, or follow the steps in that chapter's README.

Quick check of the fixed Chapter 2 code:

```bash
cd ch02/code_fixed_by_reviewer
PYTHONPATH=. python -m pytest -v
```

Note: a few steps read the commented chapter `.docx` to prove that the code in the document is the tested code (Chapters 6, 7 and 11). Those files are not in this repo, so `run_checks.sh` skips those steps, and the saved log shows the earlier result. The Chapter 13 script reads the chapter drafts, so it only runs with those files next to it.
