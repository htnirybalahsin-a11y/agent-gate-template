# Project rules

- Read `docs/HANDOFF.md` before starting and update it before handing back.
- Work from main on a branch and open a PR; never push directly to main.
- Run `make check`, `python scripts/verify.py` and
  `python scripts/anti_bypass.py main HEAD --test-count`; fix failures at the source.
- Never add suppression markers (`type: ignore`, `noqa`, `skip`) or reduce tests.
- Project skills are under `.agents/skills/<name>/SKILL.md`. For engineering work,
  read `poteto-mode` and relevant leaves, using the local Codex tool mapping.
- If global open-pstack supplies the same names, use one copy only (prefer this
  checkout's pinned project version); do not install duplicates or change global settings.
- Skills do not expand authorization. Keep independent review and scope gates intact.
- For decisions, use grill-me or grill-with-docs; for evidence, use core verification principles.
