#!/usr/bin/env python3
"""Post Bitbucket Cloud PR inline comments from a structured JSON file."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from bitbucket_auth import cloud_headers, env, load_env_file


MARKER_PREFIX = "android-pr-reviewer:inline:"


@dataclass(frozen=True)
class InlineCommentGroup:
    path: str
    line: int
    finding_ids: tuple[str, ...]
    body: str
    severity: str | None = None


def request_json(url: str, headers: dict[str, str], method: str = "GET", payload: dict | None = None) -> dict:
    data = json.dumps(payload).encode() if payload is not None else None
    req_headers = headers | ({"Content-Type": "application/json"} if payload is not None else {})
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return json.loads(res.read())
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{exc.code} {exc.reason}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"request failed: {exc.reason}") from exc


def request_text(url: str, headers: dict[str, str]) -> str:
    req = urllib.request.Request(url, headers=headers | {"Accept": "text/x-diff"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return res.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{exc.code} {exc.reason}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"request failed: {exc.reason}") from exc


def cloud_context(args: argparse.Namespace) -> tuple[str, str]:
    workspace = args.workspace or env("BITBUCKET_WORKSPACE")
    repo = args.repo or env("BITBUCKET_REPO_SLUG")
    if not workspace or not repo:
        raise SystemExit(
            "Missing Bitbucket Cloud context. Provide --workspace/--repo or "
            "BITBUCKET_WORKSPACE/BITBUCKET_REPO_SLUG."
        )
    return workspace, repo


def auth_headers(args: argparse.Namespace) -> dict[str, str]:
    username = args.username or env("BITBUCKET_USERNAME")
    app_password = args.app_password or env("BITBUCKET_APP_PASSWORD")
    token = args.token or env("BITBUCKET_TOKEN") or env("BITBUCKET_API_TOKEN")
    return cloud_headers(username, app_password, token)


def api_base(workspace: str, repo: str) -> str:
    return (
        "https://api.bitbucket.org/2.0/repositories/"
        f"{urllib.parse.quote(workspace)}/{urllib.parse.quote(repo)}"
    )


def load_inline_comment_groups(path: Path) -> list[InlineCommentGroup]:
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid comments JSON: {exc}") from exc

    raw_groups = data.get("inline_comments") if isinstance(data, dict) else None
    if not isinstance(raw_groups, list):
        raise SystemExit("comments file must contain an inline_comments list.")

    groups: list[InlineCommentGroup] = []
    seen_locations: dict[tuple[str, int], int] = {}
    for index, raw in enumerate(raw_groups, start=1):
        if not isinstance(raw, dict):
            raise SystemExit(f"inline_comments[{index}] must be an object.")

        comment_path = raw.get("path")
        line = raw.get("line")
        body = raw.get("body")
        finding_ids = raw.get("finding_ids")
        severity = raw.get("severity")

        if not isinstance(comment_path, str) or not comment_path.strip():
            raise SystemExit(f"inline_comments[{index}].path is required.")
        if not isinstance(line, int) or line <= 0:
            raise SystemExit(f"inline_comments[{index}].line must be a positive integer.")
        if not isinstance(body, str) or not body.strip():
            raise SystemExit(f"inline_comments[{index}].body is empty.")
        if not isinstance(finding_ids, list) or not finding_ids:
            raise SystemExit(f"inline_comments[{index}].finding_ids must be a non-empty list.")
        if not all(isinstance(finding_id, str) and finding_id.strip() for finding_id in finding_ids):
            raise SystemExit(f"inline_comments[{index}].finding_ids must contain non-empty strings.")
        if severity is not None and not isinstance(severity, str):
            raise SystemExit(f"inline_comments[{index}].severity must be a string when provided.")

        key = (comment_path.strip(), line)
        if key in seen_locations:
            raise SystemExit(
                "comments file must contain one inline comment group per path and line; "
                f"duplicate location {comment_path}:{line} at indexes {seen_locations[key]} and {index}."
            )
        seen_locations[key] = index

        groups.append(
            InlineCommentGroup(
                path=comment_path.strip(),
                line=line,
                finding_ids=tuple(finding_id.strip() for finding_id in finding_ids),
                body=body.strip(),
                severity=severity.strip() if isinstance(severity, str) else None,
            )
        )

    return groups


def parse_added_lines(diff_text: str) -> set[tuple[str, int]]:
    added: set[tuple[str, int]] = set()
    current_path: str | None = None
    new_line: int | None = None

    for line in diff_text.splitlines():
        if line.startswith("diff --git "):
            current_path = None
            new_line = None
            continue
        if line.startswith("+++ "):
            marker = line[4:]
            if marker == "/dev/null":
                current_path = None
            elif marker.startswith("b/"):
                current_path = marker[2:]
            else:
                current_path = marker
            continue
        if line.startswith("@@ "):
            marker = line.split("@@", 2)[1].strip()
            new_part = next((part for part in marker.split() if part.startswith("+")), None)
            if not new_part:
                new_line = None
                continue
            start = new_part[1:].split(",", 1)[0]
            new_line = int(start)
            continue
        if current_path is None or new_line is None:
            continue
        if line.startswith("+") and not line.startswith("+++"):
            added.add((current_path, new_line))
            new_line += 1
        elif line.startswith("-") and not line.startswith("---"):
            continue
        else:
            new_line += 1

    return added


def marker_for(group: InlineCommentGroup) -> str:
    source = json.dumps(
        {"path": group.path, "line": group.line, "finding_ids": sorted(group.finding_ids)},
        sort_keys=True,
        separators=(",", ":"),
    )
    digest = hashlib.sha256(source.encode()).hexdigest()[:16]
    return f"<!-- {MARKER_PREFIX}{digest} -->"


def body_with_marker(group: InlineCommentGroup) -> str:
    return f"{marker_for(group)}\n{group.body}"


def group_result(group: InlineCommentGroup, **extra: Any) -> dict:
    result = {
        "path": group.path,
        "line": group.line,
        "finding_ids": list(group.finding_ids),
    }
    result.update(extra)
    return result


def empty_result() -> dict[str, list[dict]]:
    return {
        "posted": [],
        "skipped": [],
        "failed": [],
        "would_post": [],
        "would_skip": [],
        "would_fail_validation": [],
    }


def dry_run_result(
    groups: list[InlineCommentGroup],
    skipped: list[dict],
    failed: list[dict],
) -> dict[str, list[dict]]:
    result = empty_result()
    result["would_post"] = [group_result(group, marker=marker_for(group)) for group in groups]
    result["would_skip"] = skipped
    result["would_fail_validation"] = failed
    return result


def is_comment_active(comment: dict) -> bool:
    if comment.get("deleted") is True:
        return False
    state = str(comment.get("state") or "").lower()
    if state in {"resolved", "deleted"}:
        return False
    if comment.get("resolved") is True or comment.get("is_resolved") is True:
        return False
    inline = comment.get("inline") or {}
    if isinstance(inline, dict) and inline.get("outdated") is True:
        return False
    return True


def comment_author_matches(comment: dict, posting_account_uuid: str) -> bool:
    user = comment.get("user") or comment.get("author") or {}
    if not isinstance(user, dict):
        return False
    return posting_account_uuid in {
        str(user.get("uuid") or ""),
        str(user.get("account_id") or ""),
        str(user.get("username") or ""),
        str(user.get("nickname") or ""),
    }


def find_own_active_duplicate(
    group: InlineCommentGroup,
    comments: list[dict],
    posting_account_uuid: str | None,
) -> dict | None:
    if not posting_account_uuid:
        return None

    marker = marker_for(group)
    for comment in comments:
        content = comment.get("content") or {}
        raw_body = content.get("raw") if isinstance(content, dict) else None
        if not isinstance(raw_body, str) or marker not in raw_body:
            continue
        if not comment_author_matches(comment, posting_account_uuid):
            continue
        if not is_comment_active(comment):
            continue
        return comment
    return None


def fetch_current_user_id(headers: dict[str, str]) -> str | None:
    data = request_json("https://api.bitbucket.org/2.0/user", headers)
    for key in ("uuid", "account_id", "username", "nickname"):
        value = data.get(key)
        if value:
            return str(value)
    return None


def fetch_existing_comments(base: str, pr: int, headers: dict[str, str]) -> list[dict]:
    url = f"{base}/pullrequests/{urllib.parse.quote(str(pr))}/comments?pagelen=100"
    comments: list[dict] = []
    while url:
        data = request_json(url, headers)
        values = data.get("values", [])
        if isinstance(values, list):
            comments.extend(value for value in values if isinstance(value, dict))
        url = data.get("next")
    return comments


def fetch_diff(base: str, pr: int, headers: dict[str, str]) -> str:
    return request_text(f"{base}/pullrequests/{urllib.parse.quote(str(pr))}/diff", headers)


def validate_against_diff(groups: list[InlineCommentGroup], added_lines: set[tuple[str, int]]) -> tuple[list[InlineCommentGroup], list[dict]]:
    valid: list[InlineCommentGroup] = []
    failed: list[dict] = []
    for group in groups:
        if (group.path, group.line) in added_lines:
            valid.append(group)
        else:
            failed.append(group_result(group, reason="anchor_invalid"))
    return valid, failed


def split_duplicates(
    groups: list[InlineCommentGroup],
    existing_comments: list[dict],
    posting_account_uuid: str | None,
) -> tuple[list[InlineCommentGroup], list[dict]]:
    pending: list[InlineCommentGroup] = []
    skipped: list[dict] = []
    for group in groups:
        duplicate = find_own_active_duplicate(group, existing_comments, posting_account_uuid)
        if duplicate:
            skipped.append(group_result(group, reason="own_active_duplicate", comment_id=duplicate.get("id")))
        else:
            pending.append(group)
    return pending, skipped


def post_inline_comment(base: str, pr: int, headers: dict[str, str], group: InlineCommentGroup) -> dict:
    payload = {
        "content": {"raw": body_with_marker(group)},
        "inline": {"to": group.line, "path": group.path},
    }
    url = f"{base}/pullrequests/{urllib.parse.quote(str(pr))}/comments"
    return request_json(url, headers, method="POST", payload=payload)


def post_groups(base: str, pr: int, headers: dict[str, str], groups: list[InlineCommentGroup]) -> tuple[list[dict], list[dict]]:
    posted: list[dict] = []
    failed: list[dict] = []
    for group in groups:
        try:
            data = post_inline_comment(base, pr, headers, group)
        except RuntimeError as exc:
            failed.append(group_result(group, reason="post_failed", error=str(exc)))
            continue
        posted.append(group_result(group, comment_id=data.get("id")))
    return posted, failed


def write_result(result: dict, result_file: str | None) -> None:
    output = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
    if result_file:
        Path(result_file).write_text(output + "\n")
    print(output)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pr", required=True, type=int, help="Pull request number")
    parser.add_argument("--comments-file", required=True, help="JSON file containing inline_comments")
    parser.add_argument("--result-file", help="Optional path for structured JSON result")
    parser.add_argument("--diff-file", help="Optional local unified diff file for anchor validation")
    parser.add_argument("--dry-run", action="store_true", help="Validate and report what would be posted")
    parser.add_argument("--workspace", help="Bitbucket Cloud workspace slug")
    parser.add_argument("--repo", help="Repository slug")
    parser.add_argument("--username", help="Bitbucket Cloud username")
    parser.add_argument("--app-password", help="Bitbucket Cloud app password")
    parser.add_argument("--token", help="Bearer token for Bitbucket Cloud")
    parser.add_argument(
        "--posting-account-id",
        help="Posting account uuid/account_id/username for duplicate detection. Defaults to GET /user.",
    )
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Path to .env file. Existing shell environment variables take precedence.",
    )
    args = parser.parse_args()
    load_env_file(Path(args.env_file))

    groups = load_inline_comment_groups(Path(args.comments_file))
    headers = auth_headers(args)
    workspace, repo = cloud_context(args)
    base = api_base(workspace, repo)

    try:
        diff_text = Path(args.diff_file).read_text() if args.diff_file else fetch_diff(base, args.pr, headers)
        valid_groups, failed_validation = validate_against_diff(groups, parse_added_lines(diff_text))
        posting_account_id = args.posting_account_id or fetch_current_user_id(headers)
        existing_comments = fetch_existing_comments(base, args.pr, headers)
        pending_groups, skipped = split_duplicates(valid_groups, existing_comments, posting_account_id)
    except RuntimeError as exc:
        raise SystemExit(f"Bitbucket inline comment preparation failed: {exc}") from exc

    if args.dry_run:
        write_result(dry_run_result(pending_groups, skipped, failed_validation), args.result_file)
        return 0

    posted, failed_posting = post_groups(base, args.pr, headers, pending_groups)
    result = empty_result()
    result["posted"] = posted
    result["skipped"] = skipped
    result["failed"] = failed_validation + failed_posting
    write_result(result, args.result_file)
    return 0 if not failed_posting else 1


if __name__ == "__main__":
    sys.exit(main())
