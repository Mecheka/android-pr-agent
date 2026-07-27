# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This is a **skill repository**, not an application. Its main deliverable is `android-pr-reviewer/`, an agent-runtime skill (`SKILL.md`) that reviews Bitbucket pull requests for Android Native Kotlin projects and posts findings in plain Thai. There is no build system or package manifest — only Python utility scripts and Markdown rule/reference files.

## Commands

Validate Python scripts (no build step exists):

```bash
python3 -m py_compile android-pr-reviewer/scripts/*.py
```

Sanity-check CLI entry points:

```bash
python3 android-pr-reviewer/scripts/fetch_bitbucket_pr.py --help
python3 android-pr-reviewer/scripts/post_bitbucket_comment.py --help
```

Run the test suite (there is no `__init__.py`/discovery config, so run the test file directly rather than `unittest discover`):

```bash
python3 android-pr-reviewer/tests/test_post_bitbucket_inline_comments.py
```

Fetch a PR (read-only) for manual testing — run from repo root with an explicit env file, or `cd android-pr-reviewer` to use the default `.env`:

```bash
python3 android-pr-reviewer/scripts/fetch_bitbucket_pr.py --env-file android-pr-reviewer/.env --pr 123 --out /tmp/android-pr-reviewer-pr-123
```

## Architecture

### The skill is a lazy-loading router

`android-pr-reviewer/SKILL.md` is intentionally small — it is only a router. It never inlines rule content; instead it lists a numbered **Review Process** that loads other files on demand:

1. `references/bitbucket-api.md` — only when given a PR number instead of a pasted diff (fetches via `scripts/fetch_bitbucket_pr.py`).
2. `references/rulebook.md` — always, before reviewing. Defines priority tiers (P0 Critical → P3 Low), verdict mapping (`BLOCK` / `APPROVE_WITH_COMMENTS` / `APPROVE`), and the map from topic → specific rule file under `rules/`.
3. Individual `rules/<category>/<topic>.md` files — only the ones matching the changed code (e.g. touching coroutines loads `rules/coroutine/*.md`, not the whole rules tree).
4. `references/evidence-standard.md` — only once a candidate finding exists.
5. `references/output-format.md` — only when composing the final Thai report.
6. `references/bitbucket-review.md` — only when preparing/posting inline comments.
7. `references/rule-gap-scan.md` — only if the user explicitly asks for a rule-gap audit (opt-in, never default).

When modifying the skill, preserve this lazy-loading discipline: new capabilities should be new referenced files loaded conditionally, not additions to `SKILL.md` itself.

### Hard constraints baked into the skill

These are enforced by `SKILL.md` and reference files, not by the scripts — respect them when editing skill behavior:

- Never modify PR code, generate patches, suggest fixes, approve/decline/merge, or change PR status.
- Never invent a finding without an internal Rule ID from a loaded rule file (see `references/evidence-standard.md`).
- Rule Gap Candidates (risks with no matching rule) are owner-facing only — never posted to Bitbucket, never affect the verdict, and only surfaced when the user explicitly requests a Rule Gap Scan. See `docs/adr/0001-keep-rule-gaps-out-of-posted-pr-reviews.md` for the rationale.
- Rule IDs themselves are internal — never shown in visible output or posted comments.
- Never post to Bitbucket unless the user explicitly asks; when they do, post without asking again.
- Inline comments may only anchor to added/modified lines in the reviewed diff.
- All user-facing review prose is plain Thai; verdicts/confidence/paths/line numbers stay in English.

### Scripts (`android-pr-reviewer/scripts/`)

Standard-library-only Python, stdlib `urllib` for HTTP, `argparse` CLIs, `SystemExit` for CLI failures. `bitbucket_auth.py` is shared by the others (env-file loading, header building for both Cloud token/basic-auth and Server/Data Center bearer-auth modes). `fetch_bitbucket_pr.py` is strictly read-only (metadata/diff/changed-files). `post_bitbucket_comment.py` and `post_bitbucket_inline_comments.py` are the only scripts that write to Bitbucket, and are only invoked when the user explicitly requests posting. `post_bitbucket_inline_comments.py` validates comment anchors against the diff, adds a non-secret review marker for duplicate detection (skipping only the posting account's own active duplicates), and supports `--dry-run`.

### Rules structure (`android-pr-reviewer/rules/`)

Grouped by domain: `architecture/` (Clean Architecture, MVVM, MVI), `bug-patterns/`, `coroutine/`, `dependency-injection/`, `design-patterns/`, `maintainability/`, `modular/`, `naming/`, `performance/`. Each rule file is small and single-topic; `references/rulebook.md` is the index mapping topics to files. Filenames are lowercase-hyphenated.

### Repo-level conventions (from `AGENTS.md`)

- `CONTEXT.md` is the domain glossary for this repo (defines terms like *Posted Review Comment*, *Rule Gap Candidate*, *Scrutiny Pass* — use this exact vocabulary in issues/PRs/output rather than synonyms).
- `docs/adr/` holds architecture decision records for this repo; check for conflicts before contradicting one.
- `docs/agents/` holds cross-cutting agent conventions: `issue-tracker.md` (GitHub Issues via `gh`, triage/PR conventions), `triage-labels.md` (canonical label set: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`), `domain.md` (how to consume `CONTEXT.md`/ADRs before exploring).
- `.agents/skills/setup-android-pr-reviewer/` only scaffolds `android-pr-reviewer/.env` from `.env.example` when missing — it never overwrites an existing `.env` or fills in credentials.

### Security

`android-pr-reviewer/.env` holds live Bitbucket credentials and must stay local (never commit it or paste secrets into Markdown/logs). Use `.env.example` as the template.
