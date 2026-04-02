# Harness Engineering Principles

## Sources

- OpenAI, "Harness Engineering" - https://openai.com/index/harness-engineering/
- OpenAI Cookbook, "Execution plans for Codex" - https://cookbook.openai.com/examples/codex-execution-plans
- `agents.md` open source repository - https://github.com/openai/agents.md

## Distilled principles

### 1. Build a harness, not a bigger prompt

The main unit of leverage is the environment around the agent: repository docs, scripts, tests, schemas, review gates, and feedback loops. Prompting still matters, but durable process belongs in the repo.

### 2. Keep durable knowledge in repository-local artifacts

Store commands, invariants, architecture notes, and recurring gotchas in files that travel with the codebase. This avoids rediscovery and reduces dependence on chat history.

### 3. Use `AGENTS.md` as the routing layer

`AGENTS.md` should tell an agent where to start, which commands matter, what must not be broken, and where deeper documents live. Keep it compact and link out to details.

### 4. Turn long tasks into resumable execution plans

For work that spans many files, decisions, or verification steps, keep a plan file in the repo. A good plan allows another agent to pick up the work without reconstructing context from scratch.

### 5. Translate review feedback into deterministic checks

If the same issue appears more than once, encode it. Good targets include type boundaries, schema validation, test fixtures, lints, generators, custom scripts, or checklists tied to specific files.

### 6. Make boundaries rigid and internals flexible

Natural-language agents are useful for exploration and synthesis, but boundary contracts should be explicit. Parse and validate at the edge of the system so invalid shapes fail early.

### 7. Prefer evidence over narration

A strong harness asks the agent to produce artifacts: plan updates, test output, screenshots, generated files, structured logs, and code diffs. Evidence scales better than prose reassurance.

### 8. Improve the harness every time the repo teaches you something

When a task requires extra rediscovery, add the missing breadcrumb to the repo before you finish. The harness should compound.
