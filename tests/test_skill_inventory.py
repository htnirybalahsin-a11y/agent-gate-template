"""Guard the project skill inventory, its dependency links, and frontmatter."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
ESSENTIAL = {
    "poteto-mode", "architect", "arena", "benchmark-checklist", "deslop",
    "figure-it-out", "interrogate", "in-your-own-words", "sharpen", "swarm",
    "tdd", "unslop", "show-me-your-work", "technical-writing",
    "grill-me", "grill-with-docs", "grilling", "domain-modeling",
    "principle-prove-it-works", "principle-fix-root-causes",
    "principle-attack-the-premise", "principle-explain-the-number",
    "principle-laziness-protocol",
}


def test_skill_inventory_and_frontmatter() -> None:
    directories = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    assert ESSENTIAL <= directories
    assert len([name for name in directories if name.startswith("principle-")]) >= 24
    for name in directories:
        path = SKILLS / name / "SKILL.md"
        first, metadata, _ = path.read_text(encoding="utf-8").split("---", 2)
        assert not first
        assert re.search(rf"^name: {re.escape(name)}$", metadata, re.M)
        assert re.search(r"^description:\s*\S+", metadata, re.M)


def test_skill_relative_dependencies() -> None:
    for skill in SKILLS.glob("*/SKILL.md"):
        body = skill.read_text(encoding="utf-8")
        for link in re.findall(r"\]\((\.{1,2}/[^)\s]+)\)", body):
            target = (skill.parent / link.split("#")[0]).resolve()
            assert target.is_relative_to(SKILLS.resolve()), (skill, link)
            assert target.is_file(), (skill, link)
    for name, dependencies in {
        "grill-me": ("grilling",),
        "grill-with-docs": ("grilling", "domain-modeling"),
    }.items():
        body = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
        assert all(f"../{dependency}/SKILL.md" in body for dependency in dependencies)


def test_license_and_owner_paths() -> None:
    licenses = SKILLS / "poteto-mode" / "references" / "licenses"
    for path in ("LICENSE", "LICENSE-cursor-team-kit", "LICENSE-thermos", "NOTICE.md"):
        assert (licenses / path).is_file()
    assert (SKILLS / "LICENSE-mattpocock.txt").is_file()
    owners = (ROOT / ".github" / "CODEOWNERS").read_text(encoding="utf-8").splitlines()
    for path in ("/AGENTS.md", "/.agents/skills/**", "/.github/workflows/", "/scripts/verify.py"):
        assert f"{path} @htnirybalahsin-a11y" in owners
