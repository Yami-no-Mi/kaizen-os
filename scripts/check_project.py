#!/usr/bin/env python3
"""Validate key invariants and language consistency in the Kaizen OS repository."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "kaizen_personal_os.html"
EXAMPLE_FILE = ROOT / "kaizen_os_data.example.json"
SERVER_FILE = ROOT / "kaizen_server.py"
README_FILE = ROOT / "README.md"
PUBLISHING_FILE = ROOT / "docs" / "GITHUB_PUBLISHING.md"
OWNER = "Yami-no-Mi"
REPOSITORY_URL = f"https://github.com/{OWNER}/kaizen-os"
PERSIAN_RE = re.compile(r"[\u0600-\u06FF]")


def load_embedded_plan() -> dict:
    html = HTML_FILE.read_text(encoding="utf-8")
    match = re.search(
        r'<script\s+id="plan-data"\s+type="application/json">\s*(.*?)\s*</script>',
        html,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if not match:
        raise SystemExit("FAIL: embedded plan-data JSON block was not found")
    try:
        return json.loads(match.group(1))
    except json.JSONDecodeError as error:
        raise SystemExit(f"FAIL: embedded plan is invalid JSON: {error}") from error


def validate_plan(plan: dict) -> tuple[float, float]:
    days = plan.get("days") if isinstance(plan, dict) else None
    if not isinstance(days, list) or len(days) != 7:
        raise SystemExit("FAIL: the plan must contain exactly seven days")
    tracked = 0.0
    total = 0.0
    for day in days:
        tasks = day.get("tasks") if isinstance(day, dict) else None
        if not isinstance(tasks, list):
            raise SystemExit(f"FAIL: tasks are missing for {day!r}")
        day_total = sum(float(task.get("hours", 0) or 0) for task in tasks)
        if abs(day_total - 24.0) > 0.001:
            raise SystemExit(f"FAIL: {day.get('name', 'A day')} totals {day_total} hours, not 24")
        total += day_total
        tracked += sum(float(task.get("hours", 0) or 0) for task in tasks if task.get("track") is True)
    if abs(total - 168.0) > 0.001:
        raise SystemExit(f"FAIL: weekly budget is {total} hours, not 168")
    if abs(tracked - 71.0) > 0.001:
        raise SystemExit(f"FAIL: tracked budget is {tracked} hours, not 71")
    if abs((total - tracked) - 97.0) > 0.001:
        raise SystemExit("FAIL: support time must total 97 hours")
    return total, tracked


def main() -> int:
    for path in (HTML_FILE, EXAMPLE_FILE, SERVER_FILE):
        if not path.is_file():
            raise SystemExit(f"FAIL: required project file is missing: {path.name}")

    html = HTML_FILE.read_text(encoding="utf-8")
    if f'<meta name="author" content="{OWNER}">' not in html:
        raise SystemExit("FAIL: HTML author metadata does not match the repository owner")
    if '<html lang="en" dir="ltr">' not in html:
        raise SystemExit("FAIL: HTML language/direction must be English and left-to-right")

    readme = README_FILE.read_text(encoding="utf-8")
    publishing = PUBLISHING_FILE.read_text(encoding="utf-8")
    if OWNER not in readme or REPOSITORY_URL not in readme:
        raise SystemExit("FAIL: README must identify the project owner and canonical repository URL")
    if REPOSITORY_URL not in publishing or "YOUR_USERNAME" in publishing:
        raise SystemExit("FAIL: publishing instructions must use the configured GitHub account")
    if f"Copyright (c) 2026 {OWNER}" not in (ROOT / "LICENSE").read_text(encoding="utf-8"):
        raise SystemExit("FAIL: LICENSE copyright must match the configured project owner")

    plan = load_embedded_plan()
    total, tracked = validate_plan(plan)
    example = json.loads(EXAMPLE_FILE.read_text(encoding="utf-8"))
    if example.get("schemaVersion") != 2 or example.get("app") != "kaizen-personal-os":
        raise SystemExit("FAIL: example data has an unexpected schema")
    if example.get("plan") != plan:
        raise SystemExit("FAIL: the example JSON plan does not match the embedded plan")
    if not isinstance(example.get("weeks"), dict) or not isinstance(example.get("history"), list):
        raise SystemExit("FAIL: example JSON is missing weeks/history")

    # Keep the repository's user-facing and persisted-data artifacts fully English.
    text_extensions = {".html", ".json", ".py", ".md", ".sh", ".bat", ".yml", ".yaml", ".txt", ".cff"}
    checked = [
        path for path in ROOT.rglob("*")
        if path.is_file()
        and (path.suffix.lower() in text_extensions or path.name == ".gitignore")
        and "__pycache__" not in path.parts
        and ".venv" not in path.parts
        and path.name != "kaizen_os_data.json"  # Local user state is never a repository fixture.
    ]
    for path in checked:
        text = path.read_text(encoding="utf-8")
        if PERSIAN_RE.search(text):
            raise SystemExit(f"FAIL: non-English Persian/Arabic-script text remains in {path.relative_to(ROOT)}")

    main_script = re.findall(r"<script>(.*?)</script>", html, flags=re.DOTALL)
    if len(main_script) != 1:
        raise SystemExit("FAIL: expected one client-side JavaScript block")
    node = shutil.which("node")
    if node:
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as handle:
            handle.write(main_script[0])
            js_path = Path(handle.name)
        try:
            result = subprocess.run([node, "--check", str(js_path)], capture_output=True, text=True)
        finally:
            js_path.unlink(missing_ok=True)
        if result.returncode:
            raise SystemExit("FAIL: embedded JavaScript syntax check failed:\n" + result.stderr)
    else:
        print("WARN: Node.js is unavailable; skipped JavaScript syntax check")

    # Import the server and run its authoritative validation against the same embedded plan.
    sys.path.insert(0, str(ROOT))
    import kaizen_server  # noqa: PLC0415

    kaizen_server.validate_plan(plan)
    print("PASS: English localization, schema, and plan invariants")
    print(f"PASS: owner metadata and canonical repository URL ({OWNER})")
    print(f"PASS: {len(plan['days'])} days · {total:.0f} total hours · {tracked:.0f} tracked hours · {total-tracked:.0f} support hours")
    if node:
        print("PASS: embedded JavaScript syntax")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
