"""Shared Bitbucket auth helpers for android-pr-reviewer scripts."""

from __future__ import annotations

import base64
import os
from pathlib import Path


def load_env_file(path: Path) -> None:
    if not path.exists():
        return

    for line_number, raw_line in enumerate(path.read_text().splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            raise SystemExit(f"Invalid .env line {line_number}: expected KEY=VALUE")

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'\"")
        if not key:
            raise SystemExit(f"Invalid .env line {line_number}: empty key")
        os.environ.setdefault(key, value)


def env(name: str, default: str | None = None) -> str | None:
    value = os.environ.get(name)
    return value if value else default


def cloud_basic_headers(username: str, app_password: str) -> dict[str, str]:
    token = base64.b64encode(f"{username}:{app_password}".encode()).decode()
    return {"Authorization": f"Basic {token}", "Accept": "application/json"}


def bearer_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}", "Accept": "application/json"}


def cloud_headers(username: str | None, app_password: str | None, token: str | None) -> dict[str, str]:
    if username and app_password:
        return cloud_basic_headers(username, app_password)
    if token:
        return bearer_headers(token)

    raise SystemExit(
        "Missing Bitbucket Cloud credentials. Provide BITBUCKET_TOKEN "
        "(or BITBUCKET_API_TOKEN), or provide BITBUCKET_USERNAME and "
        "BITBUCKET_APP_PASSWORD for basic auth."
    )
