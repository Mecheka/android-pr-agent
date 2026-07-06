# Android PR Reviewer

This context defines the review language used by the Android PR reviewer skill.

## Language

**Posted Review Comment**:
The final review report posted as a general Bitbucket PR comment. It includes the verdict, summary, issue sections, inline-comment text, insufficient-context notes, conflicting-rules notes, and positive findings.
_Avoid_: Post comment, script output, inline comment only

**Posted Inline Comment**:
A Bitbucket PR comment anchored to a reviewed diff location by file path and line. It is posted only for files and lines that are part of the reviewed PR diff.
_Avoid_: Inline comment text, general review comment, file comment

**Inline Comment Group**:
One or more review findings combined into a single posted inline comment for the same reviewed diff path and line.
_Avoid_: Separate same-line comments, raw Bitbucket payload

**Unanchored Review Finding**:
A review finding that cannot be tied to a specific reviewed diff line. It belongs in the posted review comment rather than a posted inline comment.
_Avoid_: Floating inline comment, non-diff inline comment

**Inline Posting Failure**:
A failed attempt to post a specific posted inline comment while other review comments may still be posted successfully. It must be surfaced in the posted review comment rather than silently dropping the finding.
_Avoid_: Whole review failure, hidden post error

**Review Comment Marker**:
A non-secret marker embedded in a posted review comment or posted inline comment so the reviewer can recognize comments it created. It is used only with the posting account's own comments for duplicate detection.
_Avoid_: Secret marker, visible rule evidence, foreign comment ownership

**Own Active Duplicate**:
A comment from the same posting account with a matching review comment marker that is still active, unresolved, and not outdated. Only this kind of existing comment may cause the reviewer to skip posting a duplicate.
_Avoid_: User comment duplicate, resolved duplicate, outdated duplicate, foreign duplicate

**Internal Rule Evidence**:
The rule identifier and loaded rule context used by the reviewer to validate that a finding is supported. It is required for review discipline but is not shown in the posted review comment.
_Avoid_: Visible Rule ID, unsupported opinion

**Rule Gap**:
A reviewer-observed risk that is not yet covered by a loaded rule, so it cannot become a visible review finding for the current PR. It may be used as input for future rulebook improvement after human review.
_Avoid_: Unsupported finding, hidden blocker, invented rule

**Rule Gap Candidate**:
An owner-facing record of a possible rule gap observed during review. It captures the reviewed location, suspected risk, missing rule coverage, and proposed rule category, but it is not a review finding or an approved rule.
_Avoid_: Review finding, auto-approved rule, PR blocker

**Plain Thai Review Voice**:
The Thai review style used in posted review comments: polite, direct, evidence-led, and easy for Thai engineering teams to understand. It explains the issue and impact without teaching at length or suggesting implementation fixes.
_Avoid_: Literal English translation, verbose coaching, fix instructions

**Thai Review Labels**:
Human-facing report section names and explanatory field labels written in Thai for readability, while machine-like values such as verdicts, confidence levels, file paths, and line numbers remain in English. Rule IDs are kept internal and are not shown in posted review comments.
_Avoid_: English-only report headings, visible rule identifiers

**Scrutiny Pass**:
A conditional internal review pass used before the rule pass when a PR touches behavior, architecture boundaries, coroutine or lifecycle flow, data contracts, caching or state, navigation, security, performance, or production readiness. It asks whether the change is necessary, whether a smaller path exists, and whether the behavior has been traced end-to-end; only findings, insufficient-context notes, or user-requested diagnostics should appear in visible review output.
_Avoid_: Default review pass, general checklist, style review

**Reconstructed Claim**:
An internal reviewer statement inferred from the PR description and diff when the PR text is vague, incomplete, or commit-log-like. It is used to decide what behavior paths need tracing, not as visible review evidence by itself.
_Avoid_: PR claim, author intent, review finding

**Accounted Claim**:
A reconstructed claim that the reviewer has deliberately traced, down-scoped, marked as insufficient context, or ignored as noise. Every meaningful reconstructed claim should be accounted for, but only high-risk claims require deep end-to-end tracing.
_Avoid_: Fully reviewed claim, visible finding, commit checklist item

**Reviewer Setup**:
The agent-agnostic onboarding path that prepares another user to run the Android PR reviewer skill correctly. It includes human-facing setup documentation and a minimal setup skill that may create a local `.env` file from the example template, but never fills in credentials for the user.
_Avoid_: Codex-only setup, full installation automation, credential setup, reviewer execution
