"""Reviewer sketch for Chapter 9: a reviewer verdict that has teeth.
Reads the reviewer agent's final message (JSON that follows verdict.schema.json)
and decides whether the change may go on to the human approval gate.
Fails closed: FAIL, a missing file or a malformed verdict all block.
Usage: python review_gate.py verdict.json
Real reviewer step, for example (fresh agent, read-only, own instructions):
  codex exec --sandbox read-only --output-schema verdict.schema.json \
    -o verdict.json "Review the diff against main. Criteria: ..."
"""
import json, sys
path = sys.argv[1]
try:
    v = json.load(open(path))
    verdict, findings = v["verdict"], v["findings"]
    assert verdict in ("PASS", "FAIL") and isinstance(findings, list)
except Exception as e:
    print(f"BLOCKED: no valid reviewer verdict ({type(e).__name__}). Failing closed.")
    sys.exit(1)
for f in findings:
    tag = "for you" if f.get("needs_human_judgment") else "mechanical"
    print(f"  finding [{tag}] {f['criterion']}: {f['problem']}")
if verdict == "FAIL":
    print("BLOCKED: reviewer said FAIL. The change does not go on.")
    sys.exit(1)
flagged = [f for f in findings if f.get("needs_human_judgment")]
print(f"CLEARED for the human gate. {len(flagged)} judgment call(s) flagged for you. Not merged: you approve and ship.")
