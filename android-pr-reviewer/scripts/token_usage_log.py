#!/usr/bin/env python3
"""Append and inspect local android-pr-reviewer token usage history."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_LOG_FILE = Path("android-pr-reviewer/.token-usage.jsonl")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def token_value(value: int | None, unavailable: bool) -> int | None:
    if unavailable:
        return None
    return value


def append_entry(args: argparse.Namespace) -> None:
    if args.unavailable:
        input_tokens = None
        output_tokens = None
        total_tokens = None
    else:
        input_tokens = args.input
        output_tokens = args.output
        total_tokens = args.total
        if total_tokens is None and input_tokens is not None and output_tokens is not None:
            total_tokens = input_tokens + output_tokens
        if input_tokens is None and output_tokens is None and total_tokens is None:
            raise SystemExit("Provide token counts or pass --unavailable.")

    entry: dict[str, Any] = {
        "created_at": args.created_at or utc_now(),
        "pr": args.pr,
        "repo": args.repo,
        "verdict": args.verdict,
        "input_tokens": token_value(input_tokens, args.unavailable),
        "output_tokens": token_value(output_tokens, args.unavailable),
        "total_tokens": token_value(total_tokens, args.unavailable),
        "status": "unavailable" if args.unavailable else "recorded",
        "note": args.note,
    }
    entry = {key: value for key, value in entry.items() if value is not None}

    log_file = Path(args.log_file)
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with log_file.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False, sort_keys=True))
        handle.write("\n")
    print(f"Appended token usage to {log_file}")


def iter_entries(log_file: Path) -> list[dict[str, Any]]:
    if not log_file.exists():
        return []

    entries: list[dict[str, Any]] = []
    with log_file.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"Invalid JSON on {log_file}:{line_number}: {exc}") from exc
            if not isinstance(data, dict):
                raise SystemExit(f"Expected object on {log_file}:{line_number}.")
            entries.append(data)
    return entries


def text_value(value: Any) -> str:
    if value is None:
        return "-"
    return str(value)


def print_entries(entries: list[dict[str, Any]]) -> None:
    if not entries:
        print("No token usage entries found.")
        return

    headers = ["created_at", "repo", "pr", "verdict", "input", "output", "total", "status"]
    rows = []
    for entry in entries:
        rows.append(
            [
                text_value(entry.get("created_at")),
                text_value(entry.get("repo")),
                text_value(entry.get("pr")),
                text_value(entry.get("verdict")),
                text_value(entry.get("input_tokens")),
                text_value(entry.get("output_tokens")),
                text_value(entry.get("total_tokens")),
                text_value(entry.get("status")),
            ]
        )

    widths = [
        max(len(headers[index]), *(len(row[index]) for row in rows))
        for index in range(len(headers))
    ]
    print("  ".join(header.ljust(widths[index]) for index, header in enumerate(headers)))
    print("  ".join("-" * width for width in widths))
    for row in rows:
        print("  ".join(row[index].ljust(widths[index]) for index in range(len(headers))))


def list_entries(args: argparse.Namespace) -> None:
    entries = iter_entries(Path(args.log_file))
    if args.pr is not None:
        entries = [entry for entry in entries if str(entry.get("pr")) == str(args.pr)]
    if args.repo:
        entries = [entry for entry in entries if entry.get("repo") == args.repo]
    if args.limit:
        entries = entries[-args.limit :]

    if args.json:
        print(json.dumps(entries, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print_entries(entries)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--log-file",
        default=str(DEFAULT_LOG_FILE),
        help="Path to the local JSONL token usage log.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    append_parser = subparsers.add_parser("append", help="Append one review token usage entry.")
    append_parser.add_argument("--input", type=int, help="Input token count.")
    append_parser.add_argument("--output", type=int, help="Output token count.")
    append_parser.add_argument("--total", type=int, help="Total token count.")
    append_parser.add_argument(
        "--unavailable",
        action="store_true",
        help="Record that exact token counts were unavailable.",
    )
    append_parser.add_argument("--pr", help="Pull request number or identifier.")
    append_parser.add_argument("--repo", help="Repository slug or name.")
    append_parser.add_argument("--verdict", help="Review verdict.")
    append_parser.add_argument("--note", help="Owner-facing note for this entry.")
    append_parser.add_argument("--created-at", help="Override timestamp, defaults to current UTC time.")
    append_parser.set_defaults(func=append_entry)

    list_parser = subparsers.add_parser("list", help="List historical token usage entries.")
    list_parser.add_argument("--limit", type=int, help="Show only the most recent N entries.")
    list_parser.add_argument("--pr", help="Filter by pull request number or identifier.")
    list_parser.add_argument("--repo", help="Filter by repository slug or name.")
    list_parser.add_argument("--json", action="store_true", help="Print raw JSON.")
    list_parser.set_defaults(func=list_entries)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
