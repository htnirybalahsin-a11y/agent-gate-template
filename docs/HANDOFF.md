# Project handoff

## Scope
Clean SHA-1 Python template. No product code, credentials, global plugins or external services.

## Setup
Python 3.12, Git and GNU Make. Create/activate an isolated environment, then:

```bash
python -m pip install -r requirements-dev.txt
pre-commit install
make check
python scripts/verify.py
python scripts/anti_bypass.py main HEAD --test-count
```

`quality` runs Ruff, strict mypy, pytest and a real example CLI verification. The
verification JSON appears at artifacts/verify/report.json. `anti-bypass` scans
added suppression/skip directives and compares collected tests to the base.
Keep the scanner, tests, CODEOWNERS and CI rules protected. The Owner should
enable required PRs, CODEOWNER reviews, both required job names and block direct pushes
in GitHub branch settings; committing CODEOWNERS alone does not enforce protection.

## Skills
- pstack-claude: https://github.com/michael-denyer/pstack-claude/tree/ca2100de02133c9797488df0ecd28fea6b8e801f
- mattpocock/skills: https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb

This is a skills-only, Codex repository adaptation of the upstream shared multi-harness
skills (not a native plugin install). Includes poteto-mode, all principle leaves, core
design/review/TDD/prose/evidence workflows and four grilling/domain skills. Local routing,
tool mapping, model selection and review boundaries have been adapted; no native hook,
automatic scheduling, global configuration, session-log helper or vendor-specific runner
is installed. License/NOTICE files travel with the skills. Dot can read them from an
accessible checkout; discovery in ordinary Dot chat is not guaranteed. Avoid duplicate
global and project skills when open-pstack is already installed.

## Initial acceptance
- Fresh local git repository initialized explicitly as SHA-1; no repository history
  was imported.
- 42 skill folders: 38 from pstack-claude (24 principles, 13 workflows and
  poteto-mode), plus 4 grilling/domain skills. Actual Codex app-server discovery
  returned all 42 with zero discovery errors.
- Make, CLI verification, pre-commit and anti-bypass passed. Pytest: 13 passing,
  baseline collected count 1 to 13. Disposable negative controls caught a broken
  assertion, suppression comment and reduced test count. Restored checkout clean.
- GitHub repository/template setting and CI are to be verified on delivery.
