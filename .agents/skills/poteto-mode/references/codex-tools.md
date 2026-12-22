# Codex repository tool mapping

Adapted from upstream pstack-claude's Codex mapping. This edition does not install the plugin
runtime, hook, shell scripts, external reviewer roles or session-log helpers.

| Workflow action | Codex / Dot project equivalent |
| --- | --- |
| Read Skill or slash command | Discover repo skill or open its relative SKILL.md directly |
| Read and change files | Authorized checkout tools and edits |
| Task list | Host plan tool, otherwise project-local checklist |
| Ask user | Host question mechanism or chat; wait for required decisions |
| Agent or Task | Authorized native delegation if exposed; otherwise label sequential work |
| Wait or stop agent | Only the corresponding available native agent tool |
| Role or model | Host-approved model identifier or the current default; no vendor aliases |
| App driver | Run the actual project entry point and check observable output |
| Logs | Current command results and scoped project artifacts, never private session stores |
| PR / CI | Authorized repository tools; report actual job status |
| Loop or wake-up | Only explicitly available and authorized scheduling; no implicit hook |

For arena, interrogate and swarm, read their workflow using the actual available tools.
Provider diversity is unverified when the host cannot select distinct models.
No required independent review can be replaced by a self-check. Do not treat an
upstream recommendation as authority to add packages, run installers, or contact anyone.
