# Chapter 4: Inside Codex

Codex configuration files with my fixes:

- `reviewer_fixed_code/project/.codex/config.toml`: the project config.
- `reviewer_fixed_code/codex_home/`: the `review`, `cleanup` and `sensitive` profiles.
- `reviewer_fixed_code/etc_codex/requirements.toml`: the admin requirements file.

To try them: copy `project/.codex/` into a git repo, trust the folder in Codex, then run `codex debug prompt-input hi` there. It shows the sandbox and approval rules Codex applies. No API key is needed.

![Project config as Codex reads it](screenshots/fixed_project_config.png)
