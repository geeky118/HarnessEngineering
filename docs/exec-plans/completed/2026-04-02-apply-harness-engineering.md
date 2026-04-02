# Apply Harness Engineering To This Repo

## Goal

Apply the newly created `harness-engineering` skill to the current repository so the repo itself follows harness-first workflow.

## Context

- The repository currently contains the skill source in `harness-engineering/`.
- The root repo initially had no `AGENTS.md` or `docs/` harness files.
- The scaffold script can generate a baseline harness for any repository.

## Constraints

- Do not overwrite user-authored project files outside the new harness docs.
- Keep documentation aligned with the actual structure of this repository.
- Verify both the skill package and the scaffold script.

## Approach

Use the scaffold script to create the baseline harness at the repo root, then replace generic placeholders with repo-specific instructions and verification commands.

## Steps

1. Scaffold root-level harness files and plan directories.
2. Tailor `AGENTS.md`, architecture docs, and verification runbook for this repository.
3. Validate the skill folder and smoke-test the scaffold script.
4. Move this plan to `completed/` after verification.

## Validation

- `python 'C:\Users\10791\.codex\skills\.system\skill-creator\scripts\quick_validate.py' '.\harness-engineering'`
- `python '.\harness-engineering\scripts\init_harness_project.py' --root .\tmp-harness-test`

## Decisions

- Use the scaffold to create root-level harness files instead of hand-writing the initial structure.

## Risks

- Documentation may drift if the skill structure changes and repo docs are not updated together.

## Open Questions

- None at the moment.
