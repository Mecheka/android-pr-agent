# Rule Gap Scan

Use this file only when the user explicitly asks to find rule gaps, audit the rulebook, or suggest rule improvement candidates. Normal Review must not scan for Rule Gap Candidates.

## Contract

- A Rule Gap Candidate is owner-facing only.
- Do not post Rule Gap Candidates to Bitbucket.
- Do not include Rule Gap Candidates in the normal visible PR review comment.
- Do not use Rule Gap Candidates to set `BLOCK`, `APPROVE_WITH_COMMENTS`, or `APPROVE`.
- Do not create a review finding from a Rule Gap Candidate unless an approved loaded rule already supports it.
- Return at most the top 3-5 candidates per PR, ordered by production risk.
- If no meaningful candidates are found, say `ไม่มี`.

## Candidate Lifecycle

- `candidate`: AI proposed this gap; a human has not decided whether to add or change a rule.
- `accepted`: a human agrees this should become a new or updated rule.
- `rejected`: a human rejected this because it is preference, already covered, too noisy, or not worth enforcing.

Accepted candidates may be drafted into rule patches, but rule files must not be changed unless the user explicitly confirms that change.

## Required Format

Use this format in Codex chat, markdown backlog entries, and GitHub issues:

```text
Status: candidate
Source PR: <PR number or URL, or Unavailable>
Location: <path:line or Unanchored>
Observed Pattern: <what the reviewer saw>
Suspected Risk: <what can go wrong>
Missing Rule Coverage: <why existing loaded rules do not cover it>
Proposed Rule Category: <rule file or category>
Suggested Rule Text: <candidate rule wording>
Why It Matters: <production, correctness, maintainability, performance, lifecycle, concurrency, or architecture impact>
```

## Saving Candidates

Do not save Rule Gap Candidates automatically. If the user asks to save them, use GitHub Issues with the `needs-triage` label when the work should be tracked for another person or agent. Use `docs/rule-gap-candidates.md` only when the user wants a local markdown backlog in this repository.
