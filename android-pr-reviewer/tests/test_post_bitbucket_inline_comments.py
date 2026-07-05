from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "post_bitbucket_inline_comments.py"
SCRIPTS_DIR = SCRIPT_PATH.parent


def load_module():
    sys.path.insert(0, str(SCRIPTS_DIR))
    spec = importlib.util.spec_from_file_location("post_bitbucket_inline_comments", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class InlineCommentPostingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.module = load_module()

    def write_json(self, data: dict) -> Path:
        temp = tempfile.NamedTemporaryFile("w", delete=False, suffix=".json")
        with temp:
            json.dump(data, temp)
        return Path(temp.name)

    def test_loads_inline_comment_groups_from_json(self) -> None:
        path = self.write_json(
            {
                "inline_comments": [
                    {
                        "path": "app/src/main/java/LoginViewModel.kt",
                        "line": 42,
                        "finding_ids": ["F001", "F003"],
                        "severity": "high",
                        "body": "พบ 2 ประเด็นที่ตำแหน่งนี้",
                    }
                ]
            }
        )

        groups = self.module.load_inline_comment_groups(path)

        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0].path, "app/src/main/java/LoginViewModel.kt")
        self.assertEqual(groups[0].line, 42)
        self.assertEqual(groups[0].finding_ids, ("F001", "F003"))

    def test_rejects_empty_body(self) -> None:
        path = self.write_json(
            {
                "inline_comments": [
                    {
                        "path": "app/src/main/java/LoginViewModel.kt",
                        "line": 42,
                        "finding_ids": ["F001"],
                        "body": " ",
                    }
                ]
            }
        )

        with self.assertRaises(SystemExit) as caught:
            self.module.load_inline_comment_groups(path)

        self.assertIn("body is empty", str(caught.exception))

    def test_marker_is_stable_without_exposing_finding_ids(self) -> None:
        group = self.module.InlineCommentGroup(
            path="app/src/main/java/LoginViewModel.kt",
            line=42,
            finding_ids=("F001", "F003"),
            body="comment body",
            severity="high",
        )

        marker = self.module.marker_for(group)
        body = self.module.body_with_marker(group)

        self.assertTrue(marker.startswith("<!-- android-pr-reviewer:inline:"))
        self.assertNotIn("F001", marker)
        self.assertTrue(body.startswith(marker))
        self.assertIn("comment body", body)

    def test_dry_run_uses_structured_result_schema(self) -> None:
        group = self.module.InlineCommentGroup(
            path="app/src/main/java/LoginViewModel.kt",
            line=42,
            finding_ids=("F001",),
            body="comment body",
            severity="high",
        )

        result = self.module.dry_run_result([group], skipped=[], failed=[])

        self.assertEqual(result["posted"], [])
        self.assertEqual(result["failed"], [])
        self.assertEqual(result["skipped"], [])
        self.assertEqual(result["would_post"][0]["path"], group.path)
        self.assertEqual(result["would_post"][0]["finding_ids"], ["F001"])

    def test_own_active_duplicate_is_skipped(self) -> None:
        group = self.module.InlineCommentGroup(
            path="app/src/main/java/LoginViewModel.kt",
            line=42,
            finding_ids=("F001",),
            body="comment body",
            severity="high",
        )
        marker = self.module.marker_for(group)
        comments = [
            {
                "id": 100,
                "content": {"raw": marker + "\nold body"},
                "user": {"uuid": "{bot-uuid}"},
                "deleted": False,
                "inline": {"path": group.path, "to": group.line},
            },
            {
                "id": 101,
                "content": {"raw": marker + "\nforeign body"},
                "user": {"uuid": "{other-uuid}"},
                "deleted": False,
                "inline": {"path": group.path, "to": group.line},
            },
            {
                "id": 102,
                "content": {"raw": marker + "\nresolved body"},
                "user": {"uuid": "{bot-uuid}"},
                "deleted": False,
                "state": "resolved",
                "inline": {"path": group.path, "to": group.line},
            },
        ]

        duplicate = self.module.find_own_active_duplicate(group, comments, "{bot-uuid}")

        self.assertEqual(duplicate["id"], 100)

    def test_resolved_or_outdated_comment_is_not_duplicate(self) -> None:
        group = self.module.InlineCommentGroup(
            path="app/src/main/java/LoginViewModel.kt",
            line=42,
            finding_ids=("F001",),
            body="comment body",
            severity="high",
        )
        marker = self.module.marker_for(group)
        comments = [
            {
                "id": 102,
                "content": {"raw": marker + "\nresolved body"},
                "user": {"uuid": "{bot-uuid}"},
                "state": "resolved",
                "inline": {"path": group.path, "to": group.line},
            },
            {
                "id": 103,
                "content": {"raw": marker + "\noutdated body"},
                "user": {"uuid": "{bot-uuid}"},
                "inline": {"path": group.path, "to": group.line, "outdated": True},
            },
        ]

        duplicate = self.module.find_own_active_duplicate(group, comments, "{bot-uuid}")

        self.assertIsNone(duplicate)

    def test_diff_validation_allows_only_added_lines(self) -> None:
        diff = """diff --git a/app/src/main/java/LoginViewModel.kt b/app/src/main/java/LoginViewModel.kt
--- a/app/src/main/java/LoginViewModel.kt
+++ b/app/src/main/java/LoginViewModel.kt
@@ -40,3 +40,4 @@ class LoginViewModel {
 context line
-old line
+new line
 another context
"""
        added_lines = self.module.parse_added_lines(diff)
        valid_group = self.module.InlineCommentGroup(
            path="app/src/main/java/LoginViewModel.kt",
            line=41,
            finding_ids=("F001",),
            body="comment body",
        )
        invalid_group = self.module.InlineCommentGroup(
            path="app/src/main/java/LoginViewModel.kt",
            line=40,
            finding_ids=("F002",),
            body="comment body",
        )

        valid, failed = self.module.validate_against_diff([valid_group, invalid_group], added_lines)

        self.assertEqual(valid, [valid_group])
        self.assertEqual(failed[0]["reason"], "anchor_invalid")


if __name__ == "__main__":
    unittest.main()
