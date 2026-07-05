#!/usr/bin/env python3
"""Fetch Bitbucket PR metadata, changed files, and diff using read-only APIs."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from bitbucket_auth import bearer_headers, cloud_headers as build_cloud_headers, env, load_env_file


def request(url: str, headers: dict[str, str]) -> bytes:
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return res.read()
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Bitbucket request failed: {exc.code} {exc.reason}\n{body}") from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"Bitbucket request failed: {exc.reason}") from exc


def cloud_headers(args: argparse.Namespace) -> dict[str, str]:
    username = args.username or env("BITBUCKET_USERNAME")
    app_password = args.app_password or env("BITBUCKET_APP_PASSWORD")
    token = args.token or env("BITBUCKET_TOKEN") or env("BITBUCKET_API_TOKEN")
    return build_cloud_headers(username, app_password, token)


def write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def fetch_cloud(args: argparse.Namespace) -> None:
    workspace = args.workspace or env("BITBUCKET_WORKSPACE")
    repo = args.repo or env("BITBUCKET_REPO_SLUG")
    if not all([workspace, repo]):
        raise SystemExit(
            "Missing Bitbucket Cloud context. Provide --workspace/--repo or "
            "BITBUCKET_WORKSPACE/BITBUCKET_REPO_SLUG."
        )

    api = "https://api.bitbucket.org/2.0"
    base = f"{api}/repositories/{urllib.parse.quote(workspace)}/{urllib.parse.quote(repo)}"
    pr = urllib.parse.quote(str(args.pr))
    headers = cloud_headers(args)

    metadata = request(f"{base}/pullrequests/{pr}", headers)
    diff = request(f"{base}/pullrequests/{pr}/diff", headers | {"Accept": "text/x-diff"})
    changed = request(f"{base}/pullrequests/{pr}/diffstat", headers)

    out = Path(args.out)
    write(out / "metadata.json", json.dumps(json.loads(metadata), indent=2).encode())
    write(out / "diff.patch", diff)
    write(out / "changed-files.json", json.dumps(json.loads(changed), indent=2).encode())
    print(f"Wrote Bitbucket Cloud PR {args.pr} data to {out}")


def fetch_server(args: argparse.Namespace) -> None:
    base_url = (args.base_url or env("BITBUCKET_BASE_URL") or "").rstrip("/")
    project = args.project or env("BITBUCKET_PROJECT")
    repo = args.repo or env("BITBUCKET_REPO_SLUG")
    token = args.token or env("BITBUCKET_TOKEN")
    if not all([base_url, project, repo, token]):
        raise SystemExit(
            "Missing Bitbucket Server context. Provide --base-url, --project, --repo "
            "and BITBUCKET_TOKEN."
        )

    project_q = urllib.parse.quote(project)
    repo_q = urllib.parse.quote(repo)
    pr = urllib.parse.quote(str(args.pr))
    base = f"{base_url}/rest/api/1.0/projects/{project_q}/repos/{repo_q}/pull-requests/{pr}"
    headers = bearer_headers(token)

    metadata = request(base, headers)
    diff = request(f"{base}/diff", headers | {"Accept": "text/plain"})
    changed = request(f"{base}/changes?limit=1000", headers)

    out = Path(args.out)
    write(out / "metadata.json", json.dumps(json.loads(metadata), indent=2).encode())
    write(out / "diff.patch", diff)
    write(out / "changed-files.json", json.dumps(json.loads(changed), indent=2).encode())
    print(f"Wrote Bitbucket Server PR {args.pr} data to {out}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pr", required=True, type=int, help="Pull request number")
    parser.add_argument("--out", required=True, help="Output directory")
    parser.add_argument("--server", action="store_true", help="Use Bitbucket Server/Data Center API")
    parser.add_argument("--workspace", help="Bitbucket Cloud workspace slug")
    parser.add_argument("--project", help="Bitbucket Server project key")
    parser.add_argument("--repo", help="Repository slug")
    parser.add_argument("--base-url", help="Bitbucket Server/Data Center base URL")
    parser.add_argument("--username", help="Bitbucket Cloud username")
    parser.add_argument("--app-password", help="Bitbucket Cloud app password")
    parser.add_argument("--token", help="Bearer token for Bitbucket Cloud or Server/Data Center")
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Path to .env file. Existing shell environment variables take precedence.",
    )
    args = parser.parse_args()
    load_env_file(Path(args.env_file))

    if args.server:
        fetch_server(args)
    else:
        fetch_cloud(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
