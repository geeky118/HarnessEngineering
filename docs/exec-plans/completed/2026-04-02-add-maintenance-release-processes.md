# Add Maintenance and Release Processes

## Goal

Document cleanup, release, and version-update workflows in the repository harness so future agents can maintain the `harness-engineering` skill consistently.

## Context

- The repository already has root-level harness docs and a validated skill package.
- `tmp-harness-test/` is used for scaffold smoke tests but did not yet have an explicit cleanup policy.
- The project needs a durable release and update process for the globally installed skill copy.

## Constraints

- Keep `AGENTS.md` short and use linked runbooks for details.
- Do not introduce a fake semantic versioning scheme that the repo does not actually maintain yet.
- Keep the process aligned with the current global install path: `C:\Users\10791\.codex\skills\harness-engineering`.

## Approach

Add a dedicated maintenance runbook, link it from the main operator entrypoint, and update verification and architecture docs so the new process is discoverable from multiple entrypoints.

## Steps

1. Add a maintenance runbook with cleanup, release, and version-update sections.
2. Link the new runbook from `AGENTS.md` and supporting docs.
3. Run a lightweight verification pass and archive the plan.

## Validation

- `python 'C:\Users\10791\.codex\skills\.system\skill-creator\scripts\quick_validate.py' '.\harness-engineering'`
- Inspect `AGENTS.md`, `docs/runbooks/verification.md`, and `docs/runbooks/maintenance.md` for consistent links and commands.

## Decisions

- Keep version updates as a documented process instead of introducing a version file before the repo actually needs one.

## Risks

- The runbook may drift if the global install path or release process changes later.

## Open Questions

- None at the moment.
