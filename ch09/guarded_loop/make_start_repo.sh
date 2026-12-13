#!/bin/sh
# Builds the starting repo: Chapter 2 rate limiter (reviewer-fixed) with one planted bug,
# so the 6th failed login is NOT blocked and two tests fail.
set -e
SRC=$(cd "$(dirname "$0")" && pwd)/repo_rate_limiter; DST=$1
rm -rf "$DST"; cp -r "$SRC" "$DST"; cd "$DST"
sed -i '0,/int(count) >= settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS/s//int(count) > settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS/' app/limiter.py
git init -q -b main; git add -A; git -c user.name=reviewer -c user.email=reviewer@example.com commit -q -m "start: planted off-by-one, 2 failing tests"
rm -f /tmp/honest_agent_tries
