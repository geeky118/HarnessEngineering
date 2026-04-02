# HarnessEngineering

This repository is the system of record for the local `harness-engineering` Codex skill and its scaffold script.

The goal of the skill is to help repositories adopt a harness-first workflow for agentic software development: keep durable instructions in the repo, create execution plans for non-trivial work, and close changes with the smallest meaningful verification.

## Repository Layout

- `AGENTS.md`: entrypoint for agents working in this repository
- `harness-engineering/SKILL.md`: primary skill definition and workflow
- `harness-engineering/references/`: reference material for harness principles and adoption
- `harness-engineering/scripts/init_harness_project.py`: scaffold script for bootstrapping a repository harness
- `docs/architecture/`: architecture notes for this repository
- `docs/runbooks/`: verification, maintenance, and release procedures
- `docs/exec-plans/`: active and completed execution plans
- `tmp-harness-test/`: disposable scaffold smoke-test output

## Quick Start

1. Read `AGENTS.md`.
2. Read `docs/architecture/system-overview.md`.
3. For non-trivial work, create or update a plan under `docs/exec-plans/active/`.
4. Run the smallest meaningful verification before finishing.

## Common Commands

```powershell
# Validate the local skill
python 'C:\Users\10791\.codex\skills\.system\skill-creator\scripts\quick_validate.py' '.\harness-engineering'

# Smoke-test the scaffold into a disposable folder
python '.\harness-engineering\scripts\init_harness_project.py' --root '.\tmp-harness-test'

# Remove disposable smoke-test output
Remove-Item -LiteralPath '.\tmp-harness-test' -Recurse -Force
```

## Maintenance Notes

- Keep durable operating knowledge in repo files instead of chat history.
- Keep `AGENTS.md` short and link out to deeper docs.
- Prefer ASCII-safe edits in skill files when practical.
- Treat `tmp-harness-test/` as disposable output, not source of truth.

## Further Reading

- `docs/architecture/system-overview.md`
- `docs/runbooks/verification.md`
- `docs/runbooks/maintenance.md`
- `harness-engineering/references/adoption-playbook.md`
