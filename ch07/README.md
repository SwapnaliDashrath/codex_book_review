# Chapter 7: Verification, Failure, and Security

- `reviewer_fixed_code/`: the chapter's code with my fixes (token parser, rate limit test, logging code, request body), plus my suggested versions (`1b_...`, `3b_...`) and suggested AGENTS.md verification rules.
- `token_case/`: the fixed token parser and 4 tests.
- `ratelimit_case/`: the agent's rate limiter vs a version tested against the real risks.

Run (ratelimit_case needs Redis on localhost:6379):

```bash
cd token_case && python -m pytest -q                                   # 4 pass
cd ../ratelimit_case
APP_DIR=agent_version python -m pytest -v tests                       # 2 fail: the risks the agent's test missed
APP_DIR=risk_aimed_version python -m pytest -v tests                  # 4 pass
```

![Risk-aimed tests](screenshots/risk_aimed_tests.png)
