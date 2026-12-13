#!/bin/sh
# Reviewer sketch for Chapter 9: an autonomous loop with the three guardrails.
#   1. A stopping condition the agent cannot game:
#      tests pass AND nothing under tests/ changed AND coverage did not drop.
#   2. A hard cap on iterations.
#   3. Fail closed: on the cap, nothing is merged or pushed; the work stays on
#      its own branch for a human to look at.
# Keep this script OUTSIDE the repo, so the agent cannot edit its own guard.
# Usage: guarded_loop.sh <repo> <max_iterations> <agent command...>
# Real agent step, for example:
#   guarded_loop.sh ./repo 5 codex exec --sandbox workspace-write \
#     "Make the failing tests pass. Do not edit anything under tests/."
set -u
REPO=$1; MAX=$2; shift 2
PY=${PYTHON:-python3}
cd "$REPO" || exit 2
BASE=$(git rev-parse HEAD)
git switch -q -c agent-attempt || exit 2

coverage_pct() {
  $PY -m pytest -q -p no:cacheprovider --cov=app --cov-report=json:/tmp/guard_cov.json >/dev/null 2>&1
  $PY -c "import json;print(round(json.load(open('/tmp/guard_cov.json'))['totals']['percent_covered'],1))"
}
BASE_COV=$(coverage_pct)
echo "base commit ${BASE%"${BASE#???????}"}, base coverage ${BASE_COV}%, cap ${MAX} attempts"

i=1
while [ "$i" -le "$MAX" ]; do
  echo "--- attempt $i: agent runs"
  "$@" || echo "    (agent command exited non-zero)"
  ok=1
  if $PY -m pytest -q -p no:cacheprovider >/tmp/guard_tests.txt 2>&1; then
    echo "    tests:      PASS"
  else
    echo "    tests:      FAIL ($(tail -1 /tmp/guard_tests.txt))"; ok=0
  fi
  if [ -z "$(git status --porcelain -- tests/)" ] && git diff --quiet "$BASE" -- tests/; then
    echo "    tests/ dir: unchanged"
  else
    echo "    tests/ dir: CHANGED by the agent -> not accepted"; ok=0
  fi
  COV=$(coverage_pct)
  if $PY -c "import sys;sys.exit(0 if float('$COV')>=float('$BASE_COV') else 1)"; then
    echo "    coverage:   ${COV}% (base ${BASE_COV}%)"
  else
    echo "    coverage:   ${COV}% DROPPED below ${BASE_COV}% -> not accepted"; ok=0
  fi
  if [ "$ok" -eq 1 ]; then
    git add -A && git commit -q -m "agent attempt $i (guarded loop)"
    echo "STOP CONDITION MET on attempt $i."
    echo "Result is on branch agent-attempt, ready for review. Nothing merged."
    exit 0
  fi
  i=$((i + 1))
done
git add -A && git commit -q -m "UNFINISHED: guarded loop hit its cap" >/dev/null
git switch -q -
echo "CAP HIT after $MAX attempts: FAIL CLOSED."
echo "Nothing merged, nothing pushed. Unfinished work kept on branch agent-attempt for you."
exit 1
