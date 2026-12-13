"""Reviewer 'Try this' idea: a tiny check that a context note still matches the code.
Each rule = (what the note claims, a pattern that must be true in the code)."""
import re, sys, pathlib

note = pathlib.Path(sys.argv[1]).read_text().lower()
code = pathlib.Path(sys.argv[2]).read_text()

checks = [
    (r"(?<!never )in-memory",   "note says in-memory",      lambda: "Redis" not in code),
    (r"storage is redis",       "note says Redis",          lambda: "Redis" in code),
    (r"per ip",      "note says key is per IP",  lambda: re.search(r'f"[^"]*\{ip\}"', code) is not None),
    (r"ip \+ username",    "note says IP + username",  lambda: "{ip}:{username}" in code),
]
stale = 0
for word, claim, holds in checks:
    if re.search(word, note):
        ok = holds()
        stale += not ok
        print(f"{'OK   ' if ok else 'STALE'} {claim:28} -> {'matches code' if ok else 'code disagrees'}")
print(f"\n{stale} stale claim(s)")
sys.exit(1 if stale else 0)
