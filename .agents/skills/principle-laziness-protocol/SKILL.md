---
name: principle-laziness-protocol
description: "Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem."
user-invocable: false
---
Project boundary: follow the repository AGENTS.md and the [Codex mapping](../poteto-mode/references/codex-tools.md). Use only exposed, authorized tools and model choices; do not broaden permissions or bypass gates. Independent review remains unverified if unavailable.


# Laziness Protocol

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.
