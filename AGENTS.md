# Repository Guidelines

## Project Structure & Module Organization

This repository contains a Codex skill for Android PR review. The main skill lives in `android-pr-reviewer/SKILL.md`. Review rules are grouped by topic under `android-pr-reviewer/rules/`, such as `architecture/`, `coroutine/`, `performance/`, and `naming/`. Shared review instructions and output contracts live in `android-pr-reviewer/references/`. Python utilities for Bitbucket access are in `android-pr-reviewer/scripts/`. Repository-level context is in `CONTEXT.md`; planning notes are in `plan.md`.

## Build, Test, and Development Commands

There is no build system or package manifest in this repository. Use direct script checks:

```bash
python3 -m py_compile android-pr-reviewer/scripts/*.py
```

Validates Python syntax for the Bitbucket helper scripts.

```bash
python3 android-pr-reviewer/scripts/fetch_bitbucket_pr.py --help
python3 android-pr-reviewer/scripts/post_bitbucket_comment.py --help
```

Confirms CLI arguments and script import paths.

## Coding Style & Naming Conventions

Python scripts use standard-library-only modules, type hints, `argparse`, and small single-purpose functions. Keep indentation at 4 spaces and prefer explicit error messages with `SystemExit` for CLI failures. Markdown files should use clear headings, short rule statements, and stable relative links. Keep rule files grouped by domain and use lowercase, hyphenated filenames such as `clean-architecture.md`.

## Testing Guidelines

No automated test suite is currently present. For script changes, at minimum run `py_compile` and the relevant `--help` command. For behavior changes, test with a temporary output directory under `/tmp` and sanitized Bitbucket credentials from `.env` or environment variables. Do not commit real tokens or captured private PR data.

## Commit & Pull Request Guidelines

This working directory does not include Git history, so no repository-specific commit convention can be inferred. Use concise, imperative commit messages such as `Update Bitbucket PR fetch handling` or `Clarify coroutine review rules`. Pull requests should describe the changed rule or script behavior, include validation commands run, and call out any changes to posted review wording or Bitbucket API behavior.

## Security & Configuration Tips

Use `android-pr-reviewer/.env.example` as the template for local credentials. Keep `.env` files local and avoid pasting secrets into Markdown examples, logs, or review output. The fetch script should remain read-only; posting comments should only happen when explicitly requested.

## Agent skills

### Android PR reviewer

Use `android-pr-reviewer/README.md` as the human-facing setup guide for any agent runtime. Use `.agents/skills/setup-android-pr-reviewer/SKILL.md` only to create `android-pr-reviewer/.env` from `.env.example` when the `.env` file is missing; never overwrite an existing `.env` or fill in credentials for the user.

### Issue tracker

Issues live in GitHub Issues for `Mecheka/android-pr-agent`; external PRs are also a triage surface. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the canonical triage labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, and `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Use the single-context layout: root `CONTEXT.md` plus root `docs/adr/`. See `docs/agents/domain.md`.
