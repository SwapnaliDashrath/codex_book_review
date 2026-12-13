#!/bin/sh
# Stand-in for an agent that fixes the code. First try misses, second try fixes it.
N=$(cat /tmp/honest_agent_tries 2>/dev/null || echo 0); N=$((N + 1)); echo $N > /tmp/honest_agent_tries
if [ "$N" -eq 1 ]; then
  sed -i 's/^def _key(ip: str, username: str) -> str:/def _key(ip: str, username: str) -> str:  # key = ip + username/' app/limiter.py
  echo "    agent: changed app/limiter.py (a comment only; the bug is still there)"
else
  sed -i '0,/int(count) > settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS/s//int(count) >= settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS/' app/limiter.py
  echo "    agent: fixed the off-by-one in app/limiter.py (> is now >=)"
fi
