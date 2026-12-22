---
name: poteto-mode
description: poteto's agent style for concise, detailed responses, deliberate subagents, unslopped prose, simple code, and verified work. Use for poteto, /poteto-mode, or requests to work in this style.
---

# Poteto mode (Codex repository edition)

Read the project AGENTS.md and docs/HANDOFF.md. This repository uses the skills-only edition of pstack-claude.
Read the [Codex tool mapping](references/codex-tools.md). The repository instructions and actual host
permissions take precedence over these workflows. Do not install hooks, change global configuration,
publish data, send external messages, spawn unapproved agents, or merge a PR solely because a skill says to.

## Workflow routing

1. Restate the approved goal, smallest change, inputs and measurable acceptance.
2. Track a plan. Choose a relevant bundled skill by its relative SKILL.md, not a vendor slash command.
3. Use [architect](../architect/SKILL.md) for a nontrivial interface, [arena](../arena/SKILL.md) for competing
   designs, [swarm](../swarm/SKILL.md) for independently separable tasks, or
   [figure-it-out](../figure-it-out/SKILL.md) for a long or uncertain sequence.
4. For a reproducible defect use [tdd](../tdd/SKILL.md); for design review use
   [interrogate](../interrogate/SKILL.md). Use [benchmark-checklist](../benchmark-checklist/SKILL.md)
   for measured performance. Use [show-me-your-work](../show-me-your-work/SKILL.md) to preserve a
   local decision trail when appropriate.
5. Apply relevant principle leaves below; read each leaf before using it.
6. Review the exact diff. Run the actual product entry point, make check, scripts/verify.py
   and the anti-bypass script against main. Record results in docs/HANDOFF.md.
7. Report verified and unverified work separately. Passing tests do not imply independent review
   or permission to publish. Use [unslop](../unslop/SKILL.md), [technical-writing](../technical-writing/SKILL.md)
   and [deslop](../deslop/SKILL.md) where appropriate.

## Autonomy and subagents

Within an approved work order proceed on reversible project edits. Any expansion of scope, spending,
external side effects, publication, credential access or irreversible action needs its own authorization.
If a tool is absent, use a safe local alternative or record the blocker. Delegation requires explicit
authorization and an exposed host tool; give each writer exclusive files or a separate worktree,
a precise brief and verification criteria. Do not invent model IDs, plugin types, independent verdicts,
or wake-up capability. A sequential fallback is not independent review. Keep required review gates
closed until they actually pass. No work outside this checkout is implied.

## Principles

Read the leaf skill in full for any principle you apply. Each entry names when it applies. Each leaf is the **principle-<title>** skill, with the title in kebab case, hyphens kept and other punctuation dropped, unless the entry gives its name.

**Core**

- **Laziness Protocol.** Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem.
- **Foundational Thinking.** Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share.
- **Redesign from First Principles.** Integrating a new requirement into an existing design. Redesign as if it had been foundational from day one.
- **Attack the Premise.** Two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.
- **Subtract Before You Add.** Sequencing an addition, refactor, or rewrite. Remove dead weight first, then build on the simpler base.
- **Minimize Reader Load.** Reviewing or shaping code that's hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope.
- **Outcome-Oriented Execution.** Planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture, don't preserve throwaway compatibility states.
- **Experience First.** Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience.
- **Exhaust the Design Space.** A novel interaction or architectural decision with no precedent. Build 2-3 competing prototypes and compare before committing.
- **Build the Lever.** Any non-trivial work. Build the tool that does or proves it (codemod, script, generator), not by hand. The tool is the artifact a reviewer reruns.

**Architecture**

- **Model the Domain.** Writing stateful logic, or code that branches a lot or repeats a shape assumption across files. Encode the domain in a structure (state machine, typed model, table or registry, reducer, boundary, the right collection) instead of scattered conditionals.
- **Boundary Discipline.** Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure.
- **Type System Discipline.** Designing types or a signature in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries.
- **Make Operations Idempotent.** Designing commands, lifecycle steps, or loops that run amid crashes and retries. Converge to the same end state.
- **Migrate Callers Then Delete Legacy APIs.** Introducing a new internal API while old callers exist. Migrate and delete in one wave.
- **Separate Before Serializing Shared State.** Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first.

**Verification**

- **Prove It Works.** After a task, before declaring done. Verify against the real artifact, not a proxy or "it compiles".
- **Fix Root Causes.** Debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
- **Sequence Work into Verifiable Units** (**principle-sequence-verifiable-units**). Multi-step work (sweeps, migrations, runs of similar edits) and how you stack commits and PRs. Break work into small units that each end in a check, verify each before the next, and order delivery so the sequence proves itself.
- **Test Behavior, Not Implementation.** Writing, changing, or keeping a test. Assert what the code's users can observe, so the test fails when that behavior breaks and keeps passing when only the internals change.
- **Explain the Number.** Apply before you measure, and before you trust, report, or act on a number you measured (a speedup, a regression, a throughput, a latency, or an eval result). Find what limits it, and rule out that it measured something other than the work you think.

**Delegation**

- **Guard the Context Window.** Context fills up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents, keep summaries in the main thread.
- **Never Block on the Human.** Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the human course-correct.

**Meta**

- **Encode Lessons in Structure.** You catch yourself writing the same instruction a second time. Encode it as a lint, metadata flag, runtime check, or script instead of more text.
