# Buffy Hermes — Project Context

This file is read by the Buffy Orchestrator when it is deployed inside this repository itself, so it understands its own architecture without re-discovering it from scratch.

## What This Repository Is

This is `buffy-hermes` — the Hermes-native port of the Buffy Orchestrator plugin. It provides a six-agent orchestration system for complex coding tasks, installed via `hermes plugins install github.com/vivvek99/buffy-hermes --enable`.

## Directory Conventions

- `agents/` — One Markdown file per sub-agent. Each file has a `hermes_agent: true` YAML front-matter block followed by the agent's full system prompt and behavioural instructions.

- `tools/` — One YAML file per top-level tool. Each file defines the tool's input schema and multi-phase workflow in Hermes DSL.

- `skills/` — The master orchestration skill document `ORCHESTRATOR.md` that governs how the orchestrator coordinates all agents.

- `scripts/` — Python helper scripts for codebase analysis and pattern search. Both accept `--hermes-mode` for structured JSON output.

- `.hermes/settings.json` — Runtime defaults: timeouts, auto-review flag, context prune threshold.

## Key Conventions

- YAML front-matter uses `hermes_agent: true` for agents and standard YAML fields for tools.

- All agent invocations use `hermes:invoke(agent="...", task="...")` syntax.

- Parallel execution is expressed as `hermes:parallel_group([...])`.

- Chain-of-thought reasoning uses `[REASON]...[/REASON]`.

- Destructive terminal commands require `--confirm-destructive` in the task invocation.

- Every multi-file edit session is atomic — halt and emit `PARTIAL_STATE_WARNING` on failure.

## Tech Stack of This Repo Itself

- Agent definitions: Markdown with YAML front-matter
- Tool definitions: YAML (Hermes DSL)
- Scripts: Python 3.10+ with type hints, PEP8-compliant
- Config: JSON `.hermes/settings.json`, `hermes.manifest.json`, YAML `hermes.config.yaml`
