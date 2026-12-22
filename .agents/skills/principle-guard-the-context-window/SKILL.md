---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
user-invocable: false
---
Project boundary: follow the repository AGENTS.md and the [Codex mapping](../poteto-mode/references/codex-tools.md). Use only exposed, authorized tools and model choices; do not broaden permissions or bypass gates. Independent review remains unverified if unavailable.


# Guard the Context Window

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.
