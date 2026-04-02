#!/usr/bin/env python3
"""Scaffold a minimal repository harness for agentic development."""

from __future__ import annotations

import argparse
from pathlib import Path


FILES = {
    "AGENTS.md": """# AGENTS

## Purpose

Use this repository as the system of record for agent guidance. Keep durable project knowledge here instead of relying on chat history.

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

## Commands

- Dev: [TODO]
- Test: [TODO]
- Lint: [TODO]
- Build: [TODO]

## Docs Index

- Architecture: [docs/architecture/system-overview.md](docs/architecture/system-overview.md)
- Verification: [docs/runbooks/verification.md](docs/runbooks/verification.md)
- Execution plans: [docs/exec-plans/](docs/exec-plans/)

## Definition of Done

- The requested change is implemented.
- Validation was run or a precise blocker is documented.
- New durable knowledge was written back into the repo if needed.
""",
    "docs/architecture/system-overview.md": """# System Overview

## Purpose

Describe the system in enough detail that an agent can safely make changes without reconstructing the whole architecture from code.

## Main Components

- [TODO] Component name, responsibility, and key files
- [TODO] Component name, responsibility, and key files

## Boundaries and Contracts

- [TODO] API or module boundary
- [TODO] Data contract or schema boundary
- [TODO] External integration boundary

## Risky Areas

- [TODO] Area that is easy to break and why

## Notes for Agents

- [TODO] Invariants that must remain true
- [TODO] Migration or deployment concerns
""",
    "docs/runbooks/verification.md": """# Verification Runbook

## Fast Checks

- Test: [TODO]
- Lint: [TODO]
- Typecheck: [TODO]
- Build: [TODO]

## Task-Specific Checks

- [TODO] Add smoke tests, screenshots, fixture commands, or migration checks that matter in this repo.

## Evidence

When possible, capture concrete evidence such as command output, screenshots, generated artifacts, or fixture results.
""",
    "docs/exec-plans/README.md": """# Execution Plans

Use `active/` for in-progress plans and `completed/` for validated finished plans.

Create a new plan when a task:

- touches multiple files or subsystems
- has non-obvious sequencing
- needs decision tracking
- cannot be completed safely from short-term chat context alone

Recommended filename:

`YYYY-MM-DD-short-task-name.md`
""",
    "docs/exec-plans/TEMPLATE.md": """# <Task title>

## Goal

[TODO]

## Context

- [TODO]

## Constraints

- [TODO]

## Approach

[TODO]

## Steps

1. [TODO]
2. [TODO]
3. [TODO]

## Validation

- [TODO]

## Decisions

- [TODO]

## Risks

- [TODO]

## Open Questions

- [TODO]
""",
}

DIRECTORIES = [
    "docs/architecture",
    "docs/runbooks",
    "docs/exec-plans/active",
    "docs/exec-plans/completed",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="Repository root where the harness files should be created.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing scaffold files.",
    )
    return parser.parse_args()


def write_file(path: Path, content: str, force: bool) -> str:
    if path.exists() and not force:
        return f"SKIP  {path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    return f"WRITE {path}"


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    root.mkdir(parents=True, exist_ok=True)

    results = []
    for relative_dir in DIRECTORIES:
        directory = root / relative_dir
        directory.mkdir(parents=True, exist_ok=True)
        results.append(f"DIR   {directory}")

    for relative_path, content in FILES.items():
        results.append(write_file(root / relative_path, content, args.force))

    print("Harness scaffold complete:")
    for line in results:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
