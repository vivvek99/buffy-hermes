# Changelog

## [2.0.0] — 2026-08-01

### Summary

Full port from Claude Code plugin (v1.0.0 by Ali/Xopper) to Hermes-native plugin (v2.0.0).

### Changed

- Replaced `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json` with `hermes.config.yaml` and `hermes.manifest.json`
- Converted all six agent YAML front-matter blocks from Claude Code format to Hermes `hermes_agent: true` format
- Replaced `@agent-name` invocation syntax with `hermes:invoke(agent="...", task="...")`
- Replaced `◇` tags with `[REASON]...[/REASON]`
- Replaced bare tool names (Read, Write, Edit, Glob, Grep, Bash) with Hermes prefixed equivalents
- Converted `commands/` directory to `tools/` directory with full YAML workflow definitions
- Renamed `SKILL.md` to `ORCHESTRATOR.md` and added Hermes skill front-matter

### Added

- **Thinker:** Metacognitive Audit as fifth Analysis Framework step
- **Editor:** Atomicity Contract and Diff Preview Protocol
- **Code Reviewer:** Security Surface Analysis section and `[CRITICAL]/[HIGH]/[MEDIUM]/[INFO]` severity tagging
- **Commander:** Destructive Command Guard with forbidden pattern list and `--confirm-destructive` flag requirement; structured `stdout/stderr/exit_code` output contract
- **ORCHESTRATOR.md:** Failure Recovery Protocol section
- **ORCHESTRATOR.md:** Context Budget Management section with 40% prune threshold
- `HERMES.md` project context file
- `.hermes/settings.json` runtime defaults
- `hermes.config.yaml` `on_install` message with quickstart
- `hermes.manifest.json` with full credits and `install_command` field
- Python scripts: `--format`, `--hermes-mode`, `--context`, `--output` flags; AST-based search; tech-stack detection; language line-count distribution

### Migration Guide

| Claude Code | Hermes |
|-------------|--------|
| `/plugin marketplace add Xopper/buffy-plugin` | `hermes plugins install github.com/vivvek99/buffy-hermes --enable` |
| `/plugin install buffy-orchestrator@Xopper-buffy-plugin` | (included in above) |
| `/implement {task}` | `hermes run implement "{task}"` |
| `/review {path}` | `hermes run review "{path}"` |
| `/refactor {task}` | `hermes run refactor "{task}"` |
| `@file-picker {task}` | `hermes invoke file-picker "{task}"` |
| `@thinker {task}` | `hermes invoke thinker "{task}"` |
| `@editor {task}` | `hermes invoke editor "{task}"` |
| `@code-reviewer {task}` | `hermes invoke code-reviewer "{task}"` |
| `@commander {cmd}` | `hermes invoke commander "{cmd}"` |
| `◇...◇` | `[REASON]...[/REASON]` |

### Credits

Original plugin by Ali ([@Xopper](https://github.com/Xopper/buffy-plugin)), v1.0.0, MIT License.

Based on Codebuff base2 agent architecture (https://codebuff.com).
