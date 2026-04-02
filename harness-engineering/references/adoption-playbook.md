# Harness Adoption Playbook

## For a new repository

1. Run `scripts/init_harness_project.py --root <repo-root>`.
2. Fill in real build, test, lint, and dev commands in `AGENTS.md`.
3. Replace placeholders in `docs/architecture/system-overview.md` with actual components, boundaries, and failure modes.
4. Add one reliable verification path to `docs/runbooks/verification.md`.
5. Start using `docs/exec-plans/active/` for non-trivial work immediately.

## For an existing repository

1. Inventory the actual entrypoints.
   - Package manager commands
   - Build and test commands
   - Deploy or migration steps
   - Local setup requirements
2. Create `AGENTS.md` as a short navigation layer.
   - Where to start
   - Commands that matter
   - Architecture docs to read next
   - Rules that must not be broken
3. Document the current architecture before trying to improve it.
   - Main modules and ownership boundaries
   - Input and output contracts
   - External systems
   - Known risky areas
4. Add at least one cheap verification loop.
   - Fast test subset
   - Typecheck
   - Lint
   - Smoke script
5. Upgrade recurring pain points into harness features.
   - Add scripts for repeated setup
   - Add fixtures for repeated regressions
   - Add schemas where data shape drift causes bugs

## What belongs where

- `AGENTS.md`: short operator guide and index
- `docs/architecture/`: system structure, invariants, boundaries, integration notes
- `docs/exec-plans/`: resumable plans and decision trails
- `docs/runbooks/`: validation, deploy, migration, or recovery procedures

## Definition of done for harness adoption

- A new agent can discover how to start without asking the user basic repo questions.
- The main commands are written down and current.
- Architecture boundaries and risky zones are documented.
- Non-trivial work leaves behind a resumable plan.
- At least one meaningful verification path exists and is documented.
