import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (("ruff", "check", "src", "tests", "scripts"), ("mypy",), ("pytest", "-ra"))


def main() -> int:
    for command in CHECKS:
        print(f"\n>>> {' '.join(command)}", flush=True)
        result = subprocess.run([sys.executable, "-m", *command], cwd=ROOT, check=False)
        if result.returncode:
            return result.returncode
    print("\nAll project checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
