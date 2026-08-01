# Buffy the Orchestrator for Hermes

A Hermes-native multi-agent orchestration system for complex coding tasks. Coordinates six specialised sub-agents — file discovery, code search, deep analysis, precise editing, security-aware review, and safe terminal execution — following the Codebuff base2 orchestration pattern.

## Install

```
hermes plugins install github.com/vivvek99/buffy-hermes --enable
```

That's it. All agents, tools, and skills are registered automatically.

## Quick Start

```
hermes run implement "add rate limiting to all API endpoints"
hermes run review src/auth/
hermes run refactor "extract authentication logic into separate module"
```

## Direct Agent Invocation

```
hermes invoke file-picker "find files related to user authentication"
hermes invoke code-searcher "find all usages of validateToken function"
hermes invoke thinker "analyse the best approach for implementing caching"
hermes invoke editor "implement the rate limiting middleware"
hermes invoke code-reviewer "review the changes in src/middleware/"
hermes invoke commander "npm test"
```

## Agents

| Agent | Description | Spawn Mode |
|-------|-------------|------------|
| `file-picker` | Discovers relevant files via glob, grep, directory traversal | Parallel |
| `code-searcher` | Finds definitions, usages, and import chains | Parallel |
| `thinker` | Deep architectural analysis with metacognitive audit | Sequential, forked context |
| `editor` | Precise surgical code editing with atomicity guarantees | Sequential |
| `code-reviewer` | Security-surface-aware review with severity tagging | Parallel, forked context |
| `commander` | Safe terminal execution with destructive command guard | Sequential |

## Tools

| Tool | Description |
|------|-------------|
| `implement` | Five-phase feature implementation workflow |
| `review` | Security-aware code review with severity-tagged output |
| `refactor` | Thinker-guided refactoring with full validation cycle |

## Five-Phase Workflow

```
Phase 1: Context Gathering (parallel file-picker + code-searcher)
         ↓
Phase 2: Planning (todo list + optional thinker for complex tasks)
         ↓
Phase 3: Implementation (editor with atomicity contract + diff preview)
         ↓
Phase 4: Validation (parallel: code-reviewer + typecheck + tests)
         ↓
Phase 5: Summary (max 3 bullets + 2–3 follow-up suggestions)
```

## Repository Structure

```
buffy-hermes/
├── hermes.config.yaml
├── hermes.manifest.json
├── HERMES.md
├── CHANGELOG.md
├── README.md
├── LICENSE
├── .hermes/
│   └── settings.json
├── agents/
│   ├── file-picker.md
│   ├── code-searcher.md
│   ├── thinker.md
│   ├── editor.md
│   ├── code-reviewer.md
│   └── commander.md
├── tools/
│   ├── implement.tool.yaml
│   ├── review.tool.yaml
│   └── refactor.tool.yaml
└── skills/
    └── buffy-orchestrator/
        ├── ORCHESTRATOR.md
        └── scripts/
            ├── analyze_codebase.py
            └── find_patterns.py
```

## Python Scripts

```
python3 skills/buffy-orchestrator/scripts/analyze_codebase.py . --format json
python3 skills/buffy-orchestrator/scripts/analyze_codebase.py . --format markdown
python3 skills/buffy-orchestrator/scripts/analyze_codebase.py . --hermes-mode

python3 skills/buffy-orchestrator/scripts/find_patterns.py "validateToken" --type ts,js
python3 skills/buffy-orchestrator/scripts/find_patterns.py "ClassName" --context 5 --output results.json
python3 skills/buffy-orchestrator/scripts/find_patterns.py "pattern" --hermes-mode
```

## Customising Agents

Override any agent by creating a file with the same name in your project's `.hermes/agents/` directory. Your version takes precedence over the plugin's default.

## Credits

Ported and enhanced from [Xopper/buffy-plugin](https://github.com/Xopper/buffy-plugin) (v1.0.0, MIT) by Ali.

Based on [Codebuff](https://codebuff.com) base2 agent architecture.
