---
name: harness-engineering
description: Repository harness for agentic software development. Use when the user wants a repo to follow Harness Engineering or harness-first coding practices, asks to bootstrap or maintain AGENTS.md, architecture docs, execution plans, verification loops, repo-local automation, or requests harness-first setup for future coding-agent work.
---

# Harness Engineering

## Quick Start

1. Read the nearest `AGENTS.md` before making non-trivial changes.
2. If the repository does not have a harness yet, run `scripts/init_harness_project.py --root <repo-root>`.
3. Keep durable instructions in repo files, not only in chat.
4. For multi-file, high-risk, or long-running work, create an execution plan under `docs/exec-plans/active/`.
5. Run the smallest meaningful verification after each change batch and record gaps in the repo.

## Core Workflow

### 1. Establish the harness

- Treat the repository as the system of record for agent guidance.
- Use `AGENTS.md` as the entrypoint and table of contents, not as a dumping ground.
- Link outward from `AGENTS.md` to deeper docs such as architecture notes, runbooks, and plan folders.
- Keep commands, invariants, ownership notes, and validation paths close to the code they describe.

### 2. Make work executable

- Create or update a plan file in `docs/exec-plans/active/<YYYY-MM-DD>-<slug>.md` when the task spans multiple steps, files, or decision points.
- Write plans so another agent can resume the task without the chat log.
- Include goal, constraints, approach, checkpoints, validation, evidence, and open questions.
- Move finished plans to `docs/exec-plans/completed/` only after validation is done.

### 3. Push intelligence into the repo

- Convert repeated review comments into tests, linters, type checks, generators, scripts, or documented checklists.
- Tighten boundaries so invalid states fail at compile time or test time instead of in natural-language review.
- Prefer structured config, schemas, and parsing at boundaries over informal conventions buried in prompts.
- When a workflow repeatedly requires manual setup, add or improve automation in the repo.

### 4. Close the loop with verification

- Run the cheapest verification that proves the change is real: unit tests, type checks, lint, build, snapshot, fixture, smoke test, or script output.
- Record missing validation commands in `AGENTS.md` or `docs/runbooks/verification.md`.
- If verification cannot run, say why and leave the next operator with a precise follow-up step.

## Adoption Rules

- For a new repository, scaffold the harness first, then fill in project-specific commands and architecture facts.
- For an existing repository, do not rewrite everything up front. Start by documenting entrypoints, commands, architecture boundaries, and one reliable validation path.
- Keep `AGENTS.md` short. Push detail into linked docs.
- Update the harness whenever the repo teaches you something expensive to rediscover.

## Reference Map

- Read `references/harness-principles.md` when you need the rationale and source-backed principles behind the workflow.
- Read `references/adoption-playbook.md` when bootstrapping a new repo or upgrading an existing repo.
- Read `references/exec-plan-template.md` when creating a fresh execution plan.
- Use `scripts/init_harness_project.py` to scaffold the baseline repository files.

**Appropriate for:** Templates, boilerplate code, document templates, images, icons, fonts, or any files meant to be copied or used in the final output.

---

**Not every skill requires all three types of resources.**
