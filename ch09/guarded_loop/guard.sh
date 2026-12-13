#!/bin/sh
# guard.sh: run an agent in a loop with three guardrails.
# Usage: guard.sh <max_attempts> <agent command...>
MAX=$1; shift
BASE=$(git rev-parse HEAD)
git switch -q -c agent-attempt || exit 1
for i in $(seq 1 "$MAX"); do
  "$@"                                   # the agent works
  if python -m pytest -q >/dev/null 2>&1 \
     && git diff --quiet "$BASE" -- tests/ \
     && [ -z "$(git status --porcelain -- tests/)" ]; then
    git add -A && git commit -qm "agent attempt $i"
    echo "Done on attempt $i. Review branch agent-attempt."
    exit 0                       # ready for review, not merged
  fi
done
git add -A && git commit -qm "UNFINISHED: cap hit"
git switch -q -                          # fail closed: back on main
echo "Cap of $MAX hit. Nothing merged. See branch agent-attempt."
exit 1
