# AGENTS

## Purpose

Use this repository as the system of record for maintaining the local `harness-engineering` Codex skill and its scaffold script. Keep durable project knowledge here instead of relying on chat history.

## Start Here

1. Read this file first.
2. Read [docs/architecture/system-overview.md](docs/architecture/system-overview.md).
3. For non-trivial work, create or update a plan in [docs/exec-plans/active/](docs/exec-plans/active/).
4. Run the smallest meaningful verification before finishing.

## Working Rules

- Keep this file short and link outward to deeper docs.
- Record recurring gotchas, commands, and invariants in the repo.
- Turn repeated review feedback into tests, schemas, or scripts.
- Say explicitly when verification could not run.
- Keep skill files ASCII-safe when possible because some validation helpers run with Windows default encodings.
- Treat `tmp-harness-test/` as disposable smoke-test output, not source of truth.

## Commands

- Dev: edit files under `harness-engineering/` and repo docs under `docs/`
- Test: `python 'C:\Users\10791\.codex\skills\.system\skill-creator\scripts\quick_validate.py' '.\harness-engineering'`
- Smoke: `python '.\harness-engineering\scripts\init_harness_project.py' --root .\tmp-harness-test`
- Clean smoke output: `Remove-Item -LiteralPath '.\tmp-harness-test' -Recurse -Force`
- Lint: none configured
- Build: none configured

## Docs Index

- Architecture: [docs/architecture/system-overview.md](docs/architecture/system-overview.md)
- Verification: [docs/runbooks/verification.md](docs/runbooks/verification.md)
- Maintenance and release: [docs/runbooks/maintenance.md](docs/runbooks/maintenance.md)
- Execution plans: [docs/exec-plans/](docs/exec-plans/)

## Definition of Done

- The requested change is implemented.
- Validation was run or a precise blocker is documented.
- New durable knowledge was written back into the repo if needed.
- If the skill changed, validate the skill folder and smoke-test the scaffold script.
