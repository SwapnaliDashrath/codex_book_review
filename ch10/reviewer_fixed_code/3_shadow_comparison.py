from migration import (all_records, legacy_convert, agent_migrated_convert,
                       log_divergence, every_mismatch_is_explained)
# shadow comparison: run both, compare, before committing to the new path
mismatches = []
for record in all_records:
    old = legacy_convert(record)
    new = agent_migrated_convert(record)
    if old != new:
        mismatches.append((record, old, new))
        log_divergence(record, old, new)   # the edge cases surface HERE

# you do not migrate until you understand every mismatch
assert not mismatches or every_mismatch_is_explained(mismatches)
