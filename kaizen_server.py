#!/usr/bin/env python3
"""Serve the Kaizen OS dashboard and persist its state to a sidecar JSON file.

Uses only Python's standard library. The sole persistent data source is
``kaizen_os_data.json`` next to this module and the dashboard HTML.
Requires Python 3.10 or newer.
"""
from __future__ import annotations

import json
import re
import sys
import threading
import webbrowser
from datetime import date, datetime, timedelta, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
HTML_FILE = ROOT / "kaizen_personal_os.html"
DATA_FILE = ROOT / "kaizen_os_data.json"
HOST = "127.0.0.1"
PORT = 8765
MAX_REQUEST_BYTES = 12 * 1024 * 1024
SAVE_LOCK = threading.Lock()


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def week_start_key(today: date | None = None) -> str:
    today = today or date.today()
    # Python Monday=0 ... Sunday=6; Kaizen week starts Saturday.
    offset = (today.weekday() - 5) % 7
    return (today - timedelta(days=offset)).isoformat()


def read_default_plan() -> dict[str, Any]:
    if not HTML_FILE.exists():
        raise RuntimeError(f"Dashboard HTML not found: {HTML_FILE.name}")
    html = HTML_FILE.read_text(encoding="utf-8")
    match = re.search(
        r'<script\s+id="plan-data"\s+type="application/json">\s*(.*?)\s*</script>',
        html,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if not match:
        raise RuntimeError("Could not find the embedded fixed Kaizen plan in the HTML.")
    plan = json.loads(match.group(1))
    validate_plan(plan)
    return plan


def validate_plan(plan: Any) -> None:
    if not isinstance(plan, dict) or not isinstance(plan.get("days"), list) or len(plan["days"]) != 7:
        raise ValueError("The plan must contain exactly seven days.")
    total = 0.0
    for day in plan["days"]:
        if not isinstance(day, dict) or not isinstance(day.get("tasks"), list):
            raise ValueError("A day in the plan is malformed.")
        day_total = sum(float(task.get("hours", 0) or 0) for task in day["tasks"])
        total += day_total
        if abs(day_total - 24.0) > 0.001:
            raise ValueError(f"{day.get('name', 'A day')} must total 24 hours; got {day_total}.")
    if abs(total - 168.0) > 0.001:
        raise ValueError(f"The week must total 168 hours; got {total}.")


def empty_day() -> dict[str, Any]:
    return {
        "tasks": {},
        "habits": {"morning_plan": False, "morning_walk": False, "shutdown": False},
        "sleepHours": "",
        "review": {"win": "", "blocker": "", "change": "", "evidence": "", "notes": ""},
    }


def empty_week(plan: dict[str, Any]) -> dict[str, Any]:
    return {"days": {day["id"]: empty_day() for day in plan["days"]}, "kpi": None}


def make_initial_state() -> dict[str, Any]:
    plan = read_default_plan()
    stamp = now_iso()
    week_key = week_start_key()
    return {
        "schemaVersion": 2,
        "app": "kaizen-personal-os",
        "activeWeek": week_key,
        "weeks": {week_key: empty_week(plan)},
        "history": [],
        "createdAt": stamp,
        "lastUpdated": stamp,
        "plan": plan,
        "dataNotes": "Kaizen OS primary data file. Execution logs, habits, reviews, and KPI snapshots are stored in this file.",
    }


def ensure_data_file() -> None:
    """Create the sidecar JSON if and only if it does not exist."""
    if DATA_FILE.exists():
        return
    state = make_initial_state()
    temporary = DATA_FILE.parent / ".kaizen_os_data.initializing"
    temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(DATA_FILE)
    print(f"Created missing data file: {DATA_FILE.name}", flush=True)


def read_state() -> dict[str, Any]:
    ensure_data_file()
    try:
        with DATA_FILE.open("r", encoding="utf-8") as source:
            state = json.load(source)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{DATA_FILE.name} is not valid JSON (line {exc.lineno}, column {exc.colno}).") from exc
    if not isinstance(state, dict) or state.get("schemaVersion") != 2 or state.get("app") != "kaizen-personal-os":
        raise ValueError("The sidecar file does not match Kaizen OS data schema version 2.")
    if not isinstance(state.get("weeks"), dict) or not isinstance(state.get("history"), list):
        raise ValueError("The sidecar file is missing required weeks/history data.")
    validate_plan(state.get("plan"))
    return state


def save_state(payload: Any) -> None:
    if not isinstance(payload, dict):
        raise ValueError("Request body must be a JSON object.")
    if payload.get("schemaVersion") != 2 or payload.get("app") != "kaizen-personal-os":
        raise ValueError("Only Kaizen OS schema version 2 data can be saved here.")
    if not isinstance(payload.get("weeks"), dict) or not isinstance(payload.get("history"), list):
        raise ValueError("Required weeks/history data is missing.")
    validate_plan(payload.get("plan"))
    payload["lastUpdated"] = now_iso()
    if not payload.get("createdAt"):
        payload["createdAt"] = payload["lastUpdated"]
    # Atomic replacement prevents a partially written JSON file if the process stops.
    encoded = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    # The lock plus a per-thread temp name prevents concurrent tabs from colliding.
    with SAVE_LOCK:
        temporary = DATA_FILE.parent / f".kaizen_os_data.saving-{threading.get_ident()}"
        temporary.write_text(encoded, encoding="utf-8")
        temporary.replace(DATA_FILE)


class KaizenHandler(SimpleHTTPRequestHandler):
    server_version = "KaizenOSLocal/1.0"

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, fmt: str, *args: Any) -> None:
        # Keep terminal output useful without logging request bodies or user notes.
        sys.stdout.write("[Kaizen OS] " + (fmt % args) + "\n")
        sys.stdout.flush()

    def send_json(self, status: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _local_request_allowed(self) -> bool:
        host_header = self.headers.get("Host", "")
        host_name = host_header.rsplit(":", 1)[0].strip("[]").lower()
        if host_name not in {"127.0.0.1", "localhost"}:
            self.send_json(403, {"ok": False, "error": "This local app only accepts loopback requests."})
            return False
        origin = self.headers.get("Origin")
        if origin:
            allowed = {f"http://127.0.0.1:{PORT}", f"http://localhost:{PORT}"}
            if origin.rstrip("/") not in allowed:
                self.send_json(403, {"ok": False, "error": "Cross-origin requests are not allowed."})
                return False
        return True

    def do_GET(self) -> None:  # noqa: N802 - stdlib handler contract
        if not self._local_request_allowed():
            return
        path = urlparse(self.path).path
        if path == f"/{DATA_FILE.name}" or path.startswith("/.kaizen_os_data."):
            self.send_json(404, {"ok": False, "error": "Not found."})
            return
        if path == "/api/health":
            self.send_json(200, {"ok": True, "app": "kaizen-personal-os", "dataFile": DATA_FILE.name})
            return
        if path == "/api/state":
            try:
                self.send_json(200, read_state())
            except (OSError, ValueError, RuntimeError) as exc:
                self.send_json(500, {"ok": False, "error": str(exc), "dataFile": DATA_FILE.name})
            return
        if path == "/":
            self.path = "/kaizen_personal_os.html"
        super().do_GET()

    def do_POST(self) -> None:  # noqa: N802 - stdlib handler contract
        if not self._local_request_allowed():
            return
        if urlparse(self.path).path != "/api/state":
            self.send_json(404, {"ok": False, "error": "Unknown endpoint."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json(400, {"ok": False, "error": "Invalid Content-Length."})
            return
        if length <= 0 or length > MAX_REQUEST_BYTES:
            self.send_json(413, {"ok": False, "error": "Request body is empty or too large."})
            return
        try:
            raw = self.rfile.read(length)
            payload = json.loads(raw.decode("utf-8"))
            save_state(payload)
            self.send_json(200, {"ok": True, "lastUpdated": payload["lastUpdated"], "dataFile": DATA_FILE.name})
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            self.send_json(400, {"ok": False, "error": "Request body is not valid UTF-8 JSON."})
        except (OSError, ValueError, RuntimeError) as exc:
            self.send_json(400, {"ok": False, "error": str(exc)})

    def do_OPTIONS(self) -> None:  # noqa: N802 - stdlib handler contract
        if not self._local_request_allowed():
            return
        self.send_response(204)
        self.send_header("Allow", "GET, POST, HEAD, OPTIONS")
        self.end_headers()


def main() -> int:
    global PORT
    if len(sys.argv) > 1:
        try:
            PORT = int(sys.argv[1])
        except ValueError:
            print("Usage: python kaizen_server.py [port]", file=sys.stderr)
            return 2
    try:
        ensure_data_file()
        # Validate before showing the app so a damaged file is never silently overwritten.
        read_state()
    except Exception as exc:
        print(f"Kaizen OS could not start: {exc}", file=sys.stderr)
        print("The existing data file was not replaced. Restore it from a backup or repair its JSON.", file=sys.stderr)
        return 1
    try:
        server = ThreadingHTTPServer((HOST, PORT), KaizenHandler)
    except OSError as exc:
        print(f"Could not open http://{HOST}:{PORT}/: {exc}", file=sys.stderr)
        print("Close another Kaizen OS instance or run with a different port, e.g. python kaizen_server.py 8766.", file=sys.stderr)
        return 1
    url = f"http://{HOST}:{PORT}/"
    print("\nKaizen OS is running.")
    print(f"Dashboard: {url}")
    print(f"Persistent data: {DATA_FILE}")
    print("Keep this window open while using the dashboard. Press Ctrl+C to stop.\n", flush=True)
    threading.Timer(0.7, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever(poll_interval=0.25)
    except KeyboardInterrupt:
        print("\nKaizen OS stopped.", flush=True)
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
