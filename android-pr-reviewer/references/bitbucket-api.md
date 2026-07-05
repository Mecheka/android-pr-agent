# Bitbucket Read-Only Fetching

Use this reference only when the user provides a PR number instead of a pasted diff.

## Credential Modes

Bitbucket Cloud:

- `BITBUCKET_WORKSPACE`: workspace slug.
- `BITBUCKET_REPO_SLUG`: repository slug.
- `BITBUCKET_TOKEN` or `BITBUCKET_API_TOKEN`: API token or access token used as a bearer token.
- Basic auth mode: `BITBUCKET_USERNAME` plus `BITBUCKET_APP_PASSWORD`. In auto mode, the script uses this first when both values are present.

Bitbucket Server/Data Center:

- `BITBUCKET_BASE_URL`: base URL, for example `https://bitbucket.example.com`.
- `BITBUCKET_PROJECT`: project key.
- `BITBUCKET_REPO_SLUG`: repository slug.
- `BITBUCKET_TOKEN`: bearer token with read access.

## Script

Run:

```bash
python3 android-pr-reviewer/scripts/fetch_bitbucket_pr.py --pr <number> --out <output-dir>
```

By default, the script reads `.env` from the current working directory. Use `--env-file <path>` to select another file. Existing shell environment variables take precedence over values from `.env`.

For Cloud, pass `--workspace` and `--repo` or set the matching env vars. Prefer `BITBUCKET_TOKEN` when using an API token.

For Server/Data Center, pass `--server --base-url --project --repo` or set the matching env vars.

The script writes:

- `metadata.json`
- `diff.patch`
- `changed-files.json`

Review `diff.patch` and use `metadata.json` only for PR title, description, source, and target context. Do not call approve, decline, merge, task, or build-status write endpoints.

## Posting Inline PR Comments

Use `scripts/post_bitbucket_inline_comments.py` when the user explicitly asks to post review comments inline on the Bitbucket PR diff:

```bash
python3 android-pr-reviewer/scripts/post_bitbucket_inline_comments.py \
  --pr <number> \
  --comments-file <inline-comments.json> \
  --diff-file <diff.patch> \
  --result-file <inline-result.json> \
  --env-file <path-to-env>
```

`inline-comments.json` uses reviewer-domain fields, not raw Bitbucket payloads:

```json
{
  "inline_comments": [
    {
      "path": "app/src/main/java/com/example/LoginViewModel.kt",
      "line": 42,
      "finding_ids": ["F001", "F003"],
      "severity": "high",
      "body": "พบ 2 ประเด็นที่ตำแหน่งนี้:\n\n1. ...\n2. ..."
    }
  ]
}
```

The script validates anchors against added/modified lines in the PR diff, adds a non-secret review marker, skips only own active duplicates from the posting account, posts valid inline comments, and returns structured JSON:

```json
{
  "posted": [],
  "skipped": [],
  "failed": [],
  "would_post": [],
  "would_skip": [],
  "would_fail_validation": []
}
```

Use `--dry-run` to validate payloads and inspect `would_*` results without creating comments.

## Posting General PR Comments

Use `scripts/post_bitbucket_comment.py` only when the user explicitly asks to post the review:

```bash
python3 android-pr-reviewer/scripts/post_bitbucket_comment.py \
  --pr <number> \
  --body-file <review-comment.md> \
  --env-file <path-to-env>
```

This posts a general PR comment only. When inline comments are posted successfully, summarize their count instead of duplicating every inline comment in the general summary. Include unanchored findings and inline posting failures in the general summary. Do not call approve, decline, merge, task, or build-status write endpoints.
