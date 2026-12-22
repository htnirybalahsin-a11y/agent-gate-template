import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MARKERS = re.compile(
    r"#\s*(?:type:\s*ignore\b|noqa\b)|@ts-(?:expect-error|ignore)\b|"
    r"eslint-" + r"disable|pytest\.mark\.skip|\.skip\s*\(|--no-" + r"verify"
)
HUNK = re.compile(r"^@@ .* \+(\d+)(?:,\d+)? @@")
EMPTY_TREE_ARGS = ("hash-object", "-t", "tree", "-w", "--stdin")


def git(*args: str, data: bytes | None = None) -> str:
    return subprocess.run(
        ["git", *args], input=data, capture_output=True, check=True
    ).stdout.decode("utf-8", errors="replace").strip("\n")


def marker_violations(diff: str) -> list[str]:
    findings: list[str] = []
    path = ""
    line_number = None
    for line in diff.split("\n"):
        if line.startswith("diff --git "):
            line_number = None
            path = ""
        elif (match := HUNK.match(line)) is not None:
            line_number = int(match[1])
        elif line_number is None:
            if line.startswith("+++ "):
                path = line[4:]
        elif line.startswith(("+", " ")):
            if line.startswith("+") and (marker := MARKERS.search(line[1:])):
                findings.append(f"{path}:{line_number}: added forbidden marker {marker[0]!r}")
            line_number += 1
    return findings


def collect(directory: Path) -> int:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q", "--color=no"],
        cwd=directory, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        encoding="utf-8", errors="replace", check=False,
    )
    counts = re.findall(r"(?m)^(\d+) tests? collected in \S+s$", result.stdout)
    if result.returncode == 0 and len(counts) == 1:
        return int(counts[0])
    if result.returncode == 5 and re.search(r"(?m)^no tests collected in \S+s$", result.stdout):
        return 0
    raise ValueError(f"pytest collection failed ({result.returncode}):\n{result.stdout}")


def count_commit(commit: str) -> int:
    with tempfile.TemporaryDirectory(prefix="gate-worktree-") as temporary:
        worktree = Path(temporary) / "checkout"
        git("worktree", "add", "--detach", str(worktree), commit)
        try:
            return collect(worktree)
        finally:
            git("worktree", "remove", "--force", str(worktree))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("base", help="baseline Git ref, or 'empty' for a new repository")
    parser.add_argument("head", nargs="?", help="candidate commit; omit to scan working tree")
    parser.add_argument("--test-count", action="store_true")
    parser.add_argument("--owner-approved", action="store_true",
                        help="CI only: use after verifying the GitHub review and explanation")
    args = parser.parse_args()
    if args.owner_approved and not args.test_count:
        parser.error("owner approval applies only to test-count reductions")
    try:
        baseline = (git(*EMPTY_TREE_ARGS, data=b"") if args.base == "empty" else
                    git("rev-parse", "--verify", "--end-of-options", f"{args.base}^{{commit}}"))
        head = [] if args.head is None else [
            git("rev-parse", "--verify", "--end-of-options", f"{args.head}^{{commit}}")
        ]
        diff = git("diff", "--no-ext-diff", "--no-textconv", "--text", "--unified=0",
                   "--find-renames", baseline, *head, "--")
        if findings := marker_violations(diff):
            for finding in findings:
                print(f"anti-bypass FAIL: {finding}", file=sys.stderr)
            return 1
        print("anti-bypass PASS: no added suppression or skip markers", flush=True)
        if args.test_count:
            before = 0 if args.base == "empty" else count_commit(baseline)
            after = count_commit(head[0]) if head else collect(Path.cwd())
            print(f"pytest collected tests: {before} -> {after}", flush=True)
            if after < before and not args.owner_approved:
                print("anti-bypass FAIL: collected test count decreased without Owner approval",
                      file=sys.stderr)
                return 1
            if after < before:
                print("anti-bypass: reduction accepted by verified Owner review")
        return 0
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace")
        print(f"anti-bypass ERROR: Git exited {exc.returncode}: {detail}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"anti-bypass ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
