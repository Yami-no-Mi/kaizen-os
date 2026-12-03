from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import kaizen_server  # noqa: E402


def embedded_plan() -> dict:
    html = (ROOT / "kaizen_personal_os.html").read_text(encoding="utf-8")
    match = re.search(
        r'<script\s+id="plan-data"\s+type="application/json">\s*(.*?)\s*</script>',
        html,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if not match:
        raise AssertionError("No embedded plan JSON found")
    return json.loads(match.group(1))


class ProjectIntegrityTests(unittest.TestCase):
    def test_fixed_plan_has_seven_24_hour_days(self) -> None:
        plan = embedded_plan()
        self.assertEqual(len(plan["days"]), 7)
        for day in plan["days"]:
            self.assertAlmostEqual(sum(task["hours"] for task in day["tasks"]), 24.0)
        self.assertAlmostEqual(sum(task["hours"] for day in plan["days"] for task in day["tasks"]), 168.0)

    def test_tracked_and_support_budgets_are_preserved(self) -> None:
        plan = embedded_plan()
        tracked = sum(
            task["hours"]
            for day in plan["days"]
            for task in day["tasks"]
            if task.get("track") is True
        )
        self.assertAlmostEqual(tracked, 71.0)
        self.assertAlmostEqual(168.0 - tracked, 97.0)

    def test_example_data_uses_the_embedded_plan(self) -> None:
        example = json.loads((ROOT / "kaizen_os_data.example.json").read_text(encoding="utf-8"))
        self.assertEqual(example["schemaVersion"], 2)
        self.assertEqual(example["app"], "kaizen-personal-os")
        self.assertEqual(example["plan"], embedded_plan())
        self.assertEqual(example["history"], [])

    def test_repository_identity_is_consistent(self) -> None:
        owner = "Yami-no-Mi"
        repository_url = f"https://github.com/{owner}/kaizen-os"
        html = (ROOT / "kaizen_personal_os.html").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        publishing = (ROOT / "docs" / "GITHUB_PUBLISHING.md").read_text(encoding="utf-8")
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn(f'<meta name="author" content="{owner}">', html)
        self.assertIn(repository_url, readme)
        self.assertIn(repository_url, publishing)
        self.assertNotIn("YOUR_USERNAME", publishing)
        self.assertIn(f"Copyright (c) 2026 {owner}", license_text)

    def test_server_accepts_the_fixed_plan(self) -> None:
        kaizen_server.validate_plan(embedded_plan())

    def test_missing_sidecar_is_created_without_external_dependencies(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "kaizen_os_data.json"
            with patch.object(kaizen_server, "DATA_FILE", target):
                kaizen_server.ensure_data_file()
                self.assertTrue(target.is_file())
                result = json.loads(target.read_text(encoding="utf-8"))
                self.assertEqual(result["app"], "kaizen-personal-os")
                self.assertEqual(result["plan"], embedded_plan())

    def test_existing_sidecar_is_not_overwritten(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "kaizen_os_data.json"
            original = '{"preserve": true}\n'
            target.write_text(original, encoding="utf-8")
            with patch.object(kaizen_server, "DATA_FILE", target):
                kaizen_server.ensure_data_file()
            self.assertEqual(target.read_text(encoding="utf-8"), original)

    def test_persistent_saves_use_json_and_update_timestamp(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "kaizen_os_data.json"
            state = json.loads((ROOT / "kaizen_os_data.example.json").read_text(encoding="utf-8"))
            with patch.object(kaizen_server, "DATA_FILE", target):
                kaizen_server.save_state(state)
            saved = json.loads(target.read_text(encoding="utf-8"))
            self.assertTrue(saved["lastUpdated"])
            self.assertEqual(saved["plan"], embedded_plan())


if __name__ == "__main__":
    unittest.main()
