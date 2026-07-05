#!/usr/bin/env python3
"""Post a general Bitbucket PR comment."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from bitbucket_auth import cloud_headers, env, load_env_file


def read_body(args: argparse.Namespace) -> str:
    if args.body_file:
        return Path(args.body_file).read_text()
    if args.body:
        return args.body
    if not sys.stdin.isatty():
        return sys.stdin.read()
    raise SystemExit("Provide --body, --body-file, or stdin comment text.")


def post_cloud_comment(args: argparse.Namespace, body: str) -> dict:
    workspace = args.workspace or env("BITBUCKET_WORKSPACE")
    repo = args.repo or env("BITBUCKET_REPO_SLUG")
    if not workspace or not repo:
        raise SystemExit(
            "Missing Bitbucket Cloud context. Provide --workspace/--repo or "
            "BITBUCKET_WORKSPACE/BITBUCKET_REPO_SLUG."
        )

    username = args.username or env("BITBUCKET_USERNAME")
    app_password = args.app_password or env("BITBUCKET_APP_PASSWORD")
    token = args.token or env("BITBUCKET_TOKEN") or env("BITBUCKET_API_TOKEN")
    headers = cloud_headers(username, app_password, token)
    headers = headers | {"Content-Type": "application/json"}

    url = (
        "https://api.bitbucket.org/2.0/repositories/"
        f"{urllib.parse.quote(workspace)}/{urllib.parse.quote(repo)}"
        f"/pullrequests/{urllib.parse.quote(str(args.pr))}/comments"
    )
    payload = json.dumps({"content": {"raw": body}}).encode()
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return json.loads(res.read())
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Bitbucket comment failed: {exc.code} {exc.reason}\n{error_body}") from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"Bitbucket request failed: {exc.reason}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pr", required=True, type=int, help="Pull request number")
    parser.add_argument("--body", help="Comment body")
    parser.add_argument("--body-file", help="Path to file containing comment body")
    parser.add_argument("--workspace", help="Bitbucket Cloud workspace slug")
    parser.add_argument("--repo", help="Repository slug")
    parser.add_argument("--username", help="Bitbucket Cloud username")
    parser.add_argument("--app-password", help="Bitbucket Cloud app password")
    parser.add_argument("--token", help="Bearer token for Bitbucket Cloud")
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Path to .env file. Existing shell environment variables take precedence.",
    )
    args = parser.parse_args()
    load_env_file(Path(args.env_file))

    body = read_body(args).strip()
    if not body:
        raise SystemExit("Comment body is empty.")

    data = post_cloud_comment(args, body)
    print("Bitbucket comment posted")
    print(f"comment id: {data.get('id')}")
    print(f"created_on: {data.get('created_on')}")
    html_url = ((data.get("links") or {}).get("html") or {}).get("href")
    if html_url:
        print(f"url: {html_url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
