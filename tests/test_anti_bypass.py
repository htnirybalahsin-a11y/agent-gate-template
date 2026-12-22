import pytest

from scripts.anti_bypass import marker_violations


@pytest.mark.parametrize("marker", [
    "# " + "type: ignore",
    "# " + "noqa",
    "@ts-" + "ignore",
    "@ts-" + "expect-error",
    "eslint-" + "disable",
    "pytest.mark." + "skip",
    "." + "skip(",
    "--no-" + "verify",
])
def test_rejects_each_added_marker(marker: str) -> None:
    diff = f"diff --git a/demo.py b/demo.py\n+++ b/demo.py\n@@ -7 +7 @@\n-old\n+{marker}"
    assert marker_violations(diff) == [f"b/demo.py:7: added forbidden marker {marker!r}"]


def test_ignores_deleted_markers() -> None:
    marker = "# " + "noqa"
    diff = f"diff --git a/demo.py b/demo.py\n+++ b/demo.py\n@@ -7 +7 @@\n-{marker}\n+clean"
    assert marker_violations(diff) == []
