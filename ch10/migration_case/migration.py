"""Stand-in migration for the shadow comparison (reviewer's example).

Old rows were written as naive local time (Europe/Amsterdam). Newer rows carry
an explicit offset. The agent-written converter treats naive rows as UTC, which
is the Chapter 1 / Chapter 7 timezone bug. Set NEW_CONVERTER=fixed to use the
corrected converter.
"""
import os
from datetime import datetime
from zoneinfo import ZoneInfo

LEGACY_ZONE = ZoneInfo("Europe/Amsterdam")

all_records = [
    {"id": 1, "created_at": "2024-05-02T09:30:00+02:00"},
    {"id": 2, "created_at": "2025-01-15T14:00:00+00:00"},
    {"id": 3, "created_at": "2018-11-20 08:15:00"},   # old row, no timezone
    {"id": 4, "created_at": "2024-07-09T23:10:00-04:00"},
    {"id": 5, "created_at": "2019-03-30 22:45:00"},   # old row, no timezone
    {"id": 6, "created_at": "2017-06-01 00:05:00"},   # old row, no timezone
]


def legacy_convert(record):
    ts = datetime.fromisoformat(record["created_at"])
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=LEGACY_ZONE)
    return ts.astimezone(ZoneInfo("UTC")).isoformat()


def _agent_convert_first_try(record):
    ts = datetime.fromisoformat(record["created_at"])
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=ZoneInfo("UTC"))   # the confident wrong guess
    return ts.astimezone(ZoneInfo("UTC")).isoformat()


agent_migrated_convert = (legacy_convert if os.environ.get("NEW_CONVERTER") == "fixed"
                          else _agent_convert_first_try)

EXPLAINED_CHANGES = set()   # ids of rows where a difference is intended and signed off


def log_divergence(record, old, new):
    print(f"MISMATCH id={record['id']} raw={record['created_at']!r} old={old} new={new}")


def every_mismatch_is_explained(mismatches):
    unexplained = [r["id"] for r, _, _ in mismatches if r["id"] not in EXPLAINED_CHANGES]
    if unexplained:
        print(f"unexplained mismatches: {unexplained}")
    return not unexplained
