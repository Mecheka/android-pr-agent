# Rulebook

Load this file before reviewing. Load detailed rule files only when the changed code touches that area.

## Priority

- `P0 Critical`: crash, security, data loss, data corruption.
- `P1 High`: bug, coroutine issue, lifecycle issue, memory leak, thread-safety issue.
- `P2 Medium`: performance, architecture, modular architecture, design pattern.
- `P3 Low`: readability, naming, maintainability, Kotlin style.

## Verdict Mapping

- Use `BLOCK` only when evidence is concrete, impact is meaningful, and confidence is High or Medium-High.
- Use `APPROVE_WITH_COMMENTS` for meaningful non-blocking concerns.
- Use `APPROVE` when no blocking or meaningful non-blocking concerns are found.

## Rule Loading Map

- Clean Architecture: `rules/architecture/clean-architecture.md`
- MVVM: `rules/architecture/mvvm.md`
- MVI: `rules/architecture/mvi.md`
- Module boundaries: `rules/modular/module-boundaries.md`
- Dependency direction: `rules/modular/dependency-direction.md`
- Dependency injection: `rules/dependency-injection/dependency-injection.md`
- Coroutine scope: `rules/coroutine/coroutine-scope.md`
- Dispatcher usage: `rules/coroutine/dispatcher.md`
- Flow collection and state: `rules/coroutine/flow.md`
- Cancellation: `rules/coroutine/cancellation.md`
- Android performance: `rules/performance/android-performance.md`
- Compose performance: `rules/performance/compose-performance.md`
- Memory: `rules/performance/memory.md`
- Readability: `rules/maintainability/readability.md`
- Design patterns: `rules/design-patterns/design-patterns.md`
- Android bug patterns: `rules/bug-patterns/android-bug-patterns.md`
- Lifecycle: `rules/bug-patterns/lifecycle.md`
- Thread safety: `rules/bug-patterns/thread-safety.md`
- Naming: `rules/naming/naming.md`
- Bitbucket PR fetching: `references/bitbucket-api.md`

## Conflict Resolution

Prefer the higher-priority rule. If two rules have the same priority and lead to incompatible conclusions, record both Rule IDs internally and report `กติกาขัดกัน` with the missing decision criterion. Do not show Rule IDs in the visible report.

## Comment Standard

Only comment when a loaded rule supports the issue. Combine multiple issues at the same location into one inline comment. Do not include suggested code or implementation fixes.

## Rule Gap Boundary

Risks that are not covered by an approved loaded rule are Rule Gap Candidates, not review findings. Do not create comments, verdict changes, or Bitbucket posts from them. Only scan for Rule Gap Candidates when the user explicitly asks for Rule Gap Scan, rulebook audit, or rule improvement candidates; use `references/rule-gap-scan.md` for that output.
