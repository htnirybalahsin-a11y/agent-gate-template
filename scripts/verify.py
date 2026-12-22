"""Run the sample application's entry point and preserve machine-readable evidence."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    command = [sys.executable, "-m", "gate_demo"]
    try:
        result = subprocess.run(
            command, cwd=ROOT / "src", capture_output=True, text=True, timeout=15, check=False
        )
        passed = result.returncode == 0 and result.stdout.strip() == "Hello, gate!"
        report = {
            "passed": passed,
            "command": "python -m gate_demo",
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    except (OSError, subprocess.TimeoutExpired) as error:
        report = {"passed": False, "command": "python -m gate_demo", "error": str(error)}
    destination = ROOT / "artifacts" / "verify" / "report.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"verify {'PASS' if report['passed'] else 'FAIL'}: {destination.relative_to(ROOT)}")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
