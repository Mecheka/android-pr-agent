# Scrutiny Pass

Use this file only when the PR touches behavior, architecture boundaries, coroutine or lifecycle flow, data contracts, caching or state, navigation, security, performance, or production readiness.

The scrutiny pass is internal reviewer reasoning. It helps decide what to trace, what context to inspect, and which rule files to load. Do not show scrutiny notes in the visible review output unless the user explicitly asks for diagnostics. Do not create a visible finding from scrutiny alone; every visible finding still needs an internal Rule ID from a loaded rule.

## Trigger

Run the scrutiny pass when either the PR description or the diff indicates meaningful behavior risk:

- The PR description claims a bug fix, behavior change, performance change, security change, error handling change, state change, retry change, cache change, navigation change, or architecture change.
- The diff touches ViewModel, UseCase, Repository, data source, mapper, DTO/domain/UI model, coroutine, Flow, lifecycle, Compose side effect, player or callback state, navigation route, DI binding, cache, persistence, permission, analytics, or feature flag behavior.
- The PR description claims a broad fix but the diff appears small or localized.
- The PR description is vague, incomplete, or commit-log-like.

Skip the scrutiny pass when the diff is cosmetic, text-only, test-only without production behavior implications, simple renaming, formatting-only, or otherwise does not touch production behavior.

## Reconstruct Claims

When the PR description is vague or commit-log-like, reconstruct behavior-level claims from the PR description and diff. Use the diff as the source of truth and the PR description as a hint.

Good reconstructed claims describe behavior, state, contracts, or user-visible flow:

```text
- Streamer retry behavior changed for error cases.
- Player error return-state handling changed.
- Video setting updates should no longer trigger an unexpected loop.
- A new series player overlay participates in the Watch player flow.
- Tests were updated around player settings and player state behavior.
```

Do not copy commit messages as claims. Ignore noise such as conflict fixes, ticket prefixes, typoed commit wording, repeated test-fix commits, and commit count.

## Account For Claims

Every meaningful reconstructed claim must be accounted for:

- Trace high-risk claims end-to-end as far as the diff and targeted context allow.
- Trace medium-risk claims through ownership, lifecycle, state, and boundary impact.
- Treat test-only claims as supporting signal, unless the test change reveals production behavior risk.
- Ignore noise claims deliberately.
- If a meaningful claim cannot be proven because required context is unavailable, report `บริบทไม่เพียงพอ` with the exact missing context and why it matters.

Prioritize production risk over commit-message order. Error handling, retry behavior, state transitions, lifecycle, concurrency, data loss, security, and performance claims should be traced before UI-only or test-maintenance claims.

## Targeted Context

Broader context is allowed only when it is needed to prove or reject a risk raised by the diff or reconstructed claim.

Allowed targeted context:

- Direct caller or callee of a changed function.
- State model read or written by changed code.
- Interface or contract for a changed repository, use case, player, callback, state holder, mapper, or data source.
- Lifecycle owner, Compose call site, or observer that triggers the changed flow.
- DI binding or module for a changed dependency.
- Tests directly related to the reconstructed claim.

Do not browse whole modules, review unrelated files because names are similar, inspect history to infer intent, or open files outside the diff to search for new unrelated issues.

## Rule Mapping

Use scrutiny to choose which rule files and context to load. A risk found during scrutiny becomes a visible issue only when:

1. The risk is supported by concrete diff or targeted-context evidence.
2. A loaded rule supports the finding.
3. The evidence standard in `references/evidence-standard.md` is satisfied.

If the risk is plausible but not provable, report insufficient context. If the risk only shows that a smaller implementation may exist, do not report it as a visible issue unless it maps to a loaded rule and concrete production impact.

## Visible Output

By default, do not include reconstructed claims, smaller alternatives, trace notes, or raw scrutiny notes in the final review comment or posted Bitbucket comments.

Visible output from scrutiny is limited to:

- Rule-backed findings.
- Insufficient-context notes.
- Rule conflicts.
- User-requested diagnostics when the user explicitly asks to see the scrutiny pass.

When diagnostics are requested, label them as local reviewer diagnostics and do not post them to Bitbucket unless the user explicitly asks to post that diagnostic output.
