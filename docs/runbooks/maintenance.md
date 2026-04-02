# Maintenance and Release Runbook

## tmp-harness-test Cleanup Policy

`tmp-harness-test/` exists only as disposable smoke-test output for `harness-engineering/scripts/init_harness_project.py`.

- Keep it out of the source of truth. Never edit files there as part of product work.
- Recreate it whenever you need a fresh scaffold verification.
- Remove it after smoke testing if the generated output is no longer needed for inspection.
- If you keep it temporarily, treat any contents as throwaway artifacts that may be overwritten on the next smoke test.

Cleanup command:

```powershell
Remove-Item -LiteralPath '.\tmp-harness-test' -Recurse -Force
```

## Skill Release Flow

Use this flow when the local skill under `harness-engineering/` is ready to publish into the global Codex skills directory.

1. Update the local source under `harness-engineering/`.
2. Run skill validation:
   `python 'C:\Users\10791\.codex\skills\.system\skill-creator\scripts\quick_validate.py' '.\harness-engineering'`
3. If the scaffold changed, run a smoke test:
   `python '.\harness-engineering\scripts\init_harness_project.py' --root '.\tmp-harness-test' --force`
4. Inspect the generated harness files under `tmp-harness-test/`.
5. Copy the skill into the global install location:
   `C:\Users\10791\.codex\skills\harness-engineering`
6. Re-run validation against the installed copy when possible.
7. Start a new Codex session if you need immediate discovery of the updated skill.

## Version Update Flow

Use a lightweight repository version note even though the skill does not currently have a dedicated semantic version file.

1. Create an execution plan if the update changes behavior, triggers, scaffold output, or release process.
2. Update the relevant source files:
   - `harness-engineering/SKILL.md` for trigger or workflow changes
   - `harness-engineering/references/` for durable guidance changes
   - `harness-engineering/scripts/init_harness_project.py` for scaffold changes
   - `harness-engineering/agents/openai.yaml` when display metadata or default prompt changes
3. Add a short version note at the top of the commit message or PR description describing:
   - what changed
   - whether reinstallation to the global skill directory is required
   - whether a new session is needed for discovery
4. Validate the local skill and, if applicable, smoke-test the scaffold.
5. Release the updated local copy into `C:\Users\10791\.codex\skills\harness-engineering`.

## Release Checklist

- Local source reflects the intended behavior.
- Validation passed.
- Smoke test passed if scaffold output changed.
- Global installed copy was updated.
- Any temporary smoke output was removed or intentionally left for inspection.
