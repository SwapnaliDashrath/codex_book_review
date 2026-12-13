# Codex: The AI-Native Engineer's Handbook: reviewer code

Code from my technical review of *Codex: The AI-Native Engineer's Handbook* (Packt).

Each chapter folder has:
- `reviewer_fixed_code/`: the chapter's code with my fixes, so that it runs (where the chapter prints code).
- Small runnable projects that test the chapter's claims.
- `screenshots/`: the results.

Chapter 2 also has `first_version_harness/`, the chapter's first version run against the same tests.

The book text is not included. Chapters 1 and 13 print no code, so they have no folder.

| Folder | Chapter | What is inside |
|---|---|---|
| [ch02](ch02) | Specifications and Context | Login rate limiter with fixes, first-version harness |
| [ch03](ch03) | Context at Scale | Limiter snippet and conventions.md with fixes |
| [ch04](ch04) | Inside Codex: Harness, Security and Configuration | Codex config, profiles and requirements with fixes |
| [ch05](ch05) | Programming the Agent: AGENTS.md and MCP | AGENTS.md and MCP config with fixes |
| [ch06](ch06) | Task Design and Daily Workflow | Password reset route with fixes, test app |
| [ch07](ch07) | Verification, Failure, and Security | Token parser, rate limit and logging code with fixes, risk-aimed tests |
| [ch08](ch08) | Designing Systems with AI | Notifier interface and contract test |
| [ch09](ch09) | Orchestration | Guarded agent loop, review gate |
| [ch10](ch10) | Real Engineering: Five Case Studies | Characterization test, shadow comparison, row-level security fix |
| [ch11](ch11) | Taste, Simplicity & Invisible Architecture | One-path vs two-path limiter, simplicity rules |
| [ch12](ch12) | Judgment Under Uncertainty | One-way door rules, reproducible evaluation |

## Setup

```bash
pip install -r requirements.txt
redis-server              # needed by ch02, ch03, ch06, ch07, ch09, ch11
npm i -g @openai/codex    # only to try the Codex config files in ch04, ch05, ch12 (no API key needed)
```

Each chapter's README says how to run it.
