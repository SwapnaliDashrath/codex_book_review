# Chapter 9: Orchestration

- `guarded_loop/guard.sh`: the chapter's guard script with my fixes. Run it inside a git repo: `guard.sh <max_attempts> <agent command>`.
- `guarded_loop/guarded_loop.sh`: a fuller version with three guardrails: a stop condition the agent cannot game, a hard cap, and fail closed.
- `guarded_loop/stand_in_agents/`: an honest agent and a gaming agent, so the loop runs without a model.
- `guarded_loop/make_start_repo.sh`: makes a test repo with a planted bug.
- `review_gate/`: lets a change go on only with a valid reviewer verdict.

```bash
cd guarded_loop
./make_start_repo.sh /tmp/r
./guarded_loop.sh /tmp/r 3 $PWD/stand_in_agents/honest_agent.sh    # stops when the real fix passes
# try stand_in_agents/gaming_agent.sh on a fresh repo: it is caught

cd ../review_gate
python review_gate.py verdict_fail_multi_instance.json     # blocked
python review_gate.py verdict_pass_with_flag.json          # cleared for a human
```

![Guarded loop](screenshots/guarded_loop_stop_condition.png)
![Review gate](screenshots/review_gate.png)
