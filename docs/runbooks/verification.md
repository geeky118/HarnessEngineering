# Verification Runbook

## Fast Checks

- Skill validation: `python 'C:\Users\10791\.codex\skills\.system\skill-creator\scripts\quick_validate.py' '.\harness-engineering'`
- Scaffold smoke test: `python '.\harness-engineering\scripts\init_harness_project.py' --root .\tmp-harness-test`
- Typecheck: none configured
- Lint: none configured
- Build: none configured

## Task-Specific Checks

- After changing `SKILL.md`, confirm the trigger description still matches intended user phrases.
- After changing `agents/openai.yaml`, verify it still matches the skill purpose and default prompt.
- After changing `init_harness_project.py`, inspect generated `AGENTS.md`, `docs/architecture/system-overview.md`, `docs/runbooks/verification.md`, and `docs/exec-plans/`.
- After changing release or maintenance process docs, verify `AGENTS.md` links to `docs/runbooks/maintenance.md`.
- After preparing a release, validate both the local skill and the installed global copy when practical.

## Evidence

When possible, capture concrete evidence such as:

- `Skill is valid!` from `quick_validate.py`
- scaffold output showing `WRITE` lines for the expected files
- a quick inspection of generated harness files in `tmp-harness-test/`
- installed-skill validation output after a release update
