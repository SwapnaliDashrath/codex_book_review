# Chapter 10: Real Engineering: Five Case Studies

- `reviewer_fixed_code/`: the chapter's AGENTS.md, characterization test and shadow comparison with my fixes.
- `legacy_code/`: a stand-in legacy pricing module for the characterization test.
- `migration_case/`: runnable shadow comparison.
- `incident_case/`: PostgreSQL row-level security fix and 5 cross-user tests.

```bash
PYTHONPATH=legacy_code python -m pytest reviewer_fixed_code/2_test_characterization.py   # 1 pass

cd migration_case
python shadow_comparison.py                          # stops: unexplained mismatches [3, 5, 6]
NEW_CONVERTER=fixed python shadow_comparison.py      # no mismatches, exits 0
```

incident_case needs PostgreSQL. Load `schema.sql` and `fix_policy.sql` as a superuser, set `PG_DSN` (for example `host=localhost port=5432 dbname=postgres`), then run `python -m pytest -v test_cross_user_access.py`.

![Shadow comparison](screenshots/shadow_comparison_fixed.png)
![Cross-user tests](screenshots/cross_user_tests_pass.png)
