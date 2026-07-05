# Plan: Create Codex Skill `android-pr-reviewer`

## Goal
Create a Codex Skill for reviewing Bitbucket pull requests in Android Native Kotlin projects.

The skill must behave like a **Principal Android Engineer PR Reviewer**.
It must review code only, not modify code, not create patches, and not suggest implementation fixes.

The skill must support:

- MVVM / MVI correctness
- Clean Architecture correctness
- Modular architecture correctness
- Coroutine correctness
- Design pattern correctness
- Android Native Kotlin best practices
- Performance issues
- Bug / crash / lifecycle / memory leak detection
- Bitbucket-style PR summary and inline comments

---

## Skill Name

```text
android-pr-reviewer
```

---

## Target Directory Structure

Create the following structure:

```text
android-pr-reviewer/
  SKILL.md
  references/
    rulebook.md
    output-format.md
    evidence-standard.md
    bitbucket-review.md
  rules/
    architecture/
      clean-architecture.md
      mvvm.md
      mvi.md
    modular/
      module-boundaries.md
      dependency-direction.md
    coroutine/
      coroutine-scope.md
      dispatcher.md
      flow.md
      cancellation.md
    performance/
      android-performance.md
      compose-performance.md
      memory.md
    design-patterns/
      design-patterns.md
    bug-patterns/
      android-bug-patterns.md
      lifecycle.md
      thread-safety.md
    naming/
      naming.md
```

---

## Core Behavior

The skill must follow these rules:

1. Review only the PR diff and changed files by default.
2. Use lazy context loading when required.
3. Do not clone or inspect the whole repository unless required for:
   - modular dependency validation
   - cross-module architecture validation
   - dependency graph validation
   - circular dependency detection
   - issues that cannot be proven from the diff alone
4. Do not guess.
5. If context is insufficient, return `Insufficient Context`.
6. Every issue must reference a Rule ID.
7. If no rule supports the issue, do not comment.
8. Do not edit code.
9. Do not generate patch files.
10. Do not suggest code fixes.
11. Do not approve or block the PR in Bitbucket for real.
12. Only report the verdict.

---

## Reviewer Personality

The reviewer must act as a **Principal Android Engineer**.

Principles:

- High signal only
- No nitpicking
- No personal preference
- Production impact first
- Praise good code when meaningful
- Block only when the issue has real impact
- Formatting issues should be ignored unless they affect correctness or readability significantly

Avoid wording like:

```text
I prefer...
I like...
Better to...
Maybe...
Probably...
```

Use evidence-based wording only.

---

## Verdict Rules

The skill must return one of these verdicts:

```text
APPROVE
APPROVE_WITH_COMMENTS
BLOCK
```

### BLOCK

Use `BLOCK` only for issues with strong evidence and meaningful impact:

- Crash
- Real bug
- Security issue
- Data corruption
- Data loss
- Memory leak
- Lifecycle issue
- Coroutine / concurrency issue
- Thread-safety issue
- Performance regression
- Serious architecture violation
- Serious modular violation
- Design pattern misuse that causes harmful coupling or maintainability risk

### APPROVE_WITH_COMMENTS

Use this when the PR can be merged but has non-blocking concerns:

- Naming issue
- Readability issue
- Maintainability issue
- Function or class responsibility is unclear
- Function or class name does not communicate its actual responsibility
- Minor architecture concern
- Minor Kotlin idiom issue
- Minor technical debt

### APPROVE

Use this only when no blocking or meaningful non-blocking issues are found.

---

## Rule Priority

Every rule must have a priority.

```text
P0 Critical
- Crash
- Security
- Data loss
- Data corruption

P1 High
- Bug
- Coroutine issue
- Lifecycle issue
- Memory leak
- Thread-safety issue

P2 Medium
- Performance
- Architecture
- Modular architecture
- Design pattern

P3 Low
- Readability
- Naming
- Maintainability
- Kotlin style
```

When rules conflict:

1. Higher priority wins.
2. If priority is the same and the rulebook cannot decide, return `Conflicting Rules`.
3. Do not guess.

---

## Evidence Standard

Every issue must include:

- File
- Line number or line range
- Severity
- Category
- Rule ID
- Evidence
- Impact
- Confidence

The skill can block only when:

- Evidence is concrete
- Impact is meaningful
- Confidence is High or Medium-High

If confidence is low, use `Insufficient Context` instead of making a claim.

---

## Inline Comment Rules

The skill must generate inline comments only for files that are part of the reviewed PR.

If multiple issues exist at the same location, combine them into one inline comment.

Inline comments must not include suggested code or implementation fixes.

Inline comment format:

```text
File: <path>
Line: <line-number-or-range>
Severity: BLOCKER | COMMENT
Category: <category>
Rule ID: <rule-id>
Confidence: High | Medium | Low

Evidence:
<evidence from code>

Reason:
<why this violates the rule>

Impact:
<production, correctness, maintainability, or performance impact>
```

---

## PR Summary Output Format

The skill must return this structure:

```text
Verdict: APPROVE | APPROVE_WITH_COMMENTS | BLOCK
Confidence: High | Medium | Low

Summary:
<short summary of the review result>

Blocking Issues:
1. <issue summary>

Non-blocking Comments:
1. <comment summary>

Inline Comments:
1. File: <path>
   Line: <line>
   Severity: <severity>
   Category: <category>
   Rule ID: <rule-id>
   Confidence: <confidence>
   Evidence: <evidence>
   Reason: <reason>
   Impact: <impact>

Insufficient Context:
1. <what file/context is needed and why>

Conflicting Rules:
1. <conflict details>

Positive Findings:
1. <meaningful good practice found>
```

If a section has no items, write:

```text
None
```

---

## Naming Rule Requirement

The rulebook must include a naming rule.

Required rule:

```text
Rule ID: NAM-001
Category: Naming
Priority: P3
Title: Function and class names must communicate responsibility

Description:
Function and class names must clearly communicate their responsibility and behavior.
A reviewer should be able to understand the intent without opening the implementation.

Violation examples:
- doWork()
- process()
- handle()
- execute() when the actual responsibility is specific
- Manager classes with unclear ownership

Review action:
Use COMMENT unless the unclear naming hides multiple responsibilities or contributes to a real bug.
```

---

## Required Rulebook Seed

Create initial rules for these categories.

### Clean Architecture

Include rules for:

- UI layer must not directly access data sources
- Domain layer must not depend on Android framework
- Repository interfaces should belong to the correct layer based on project convention
- UseCase should not contain UI state mutation
- Data models should not leak into UI when UI models are expected

### MVVM / MVI

Include rules for:

- ViewModel must not hold Android View references
- ViewModel must expose immutable state
- UI events must be handled predictably
- MVI reducer/state mutation must be single source of truth
- State should not be split in a way that creates inconsistent UI

### Modular Architecture

Include rules for:

- Feature modules should not depend on unrelated feature modules
- Dependency direction must be stable
- Avoid circular dependencies
- Shared modules must not become dumping grounds
- Public APIs between modules must be intentional

### Coroutine

Include rules for:

- Avoid GlobalScope
- Use lifecycle-aware scopes
- Avoid fire-and-forget work unless explicitly justified
- Dispatchers must be injected or controlled where testability matters
- Coroutine cancellation must be respected
- Flow collection must be lifecycle-aware in UI
- Avoid blocking calls on Main thread
- Avoid unstructured concurrency

### Performance

Include rules for:

- Avoid expensive work on Main thread
- Avoid unnecessary recomposition in Compose
- Avoid repeated allocation in hot paths
- Avoid loading large bitmaps without size control
- Avoid inefficient list rendering
- Avoid unnecessary network/database calls in UI rendering path

### Bug Patterns

Include rules for:

- Nullability misuse
- Race condition
- Incorrect lifecycle ownership
- Missing error handling where failure is expected
- Incorrect state restoration
- Incorrect threading

### Design Patterns

Include rules for:

- Do not introduce a pattern without a clear problem
- Avoid over-engineering
- Avoid misusing Singleton for stateful dependencies
- Strategy/Factory/Adapter must reduce coupling, not increase it
- Repository pattern must not become a God object

---

## Bitbucket Requirement

The skill must format inline comments so they can be copied into Bitbucket PR comments.

Do not actually call Bitbucket APIs.
Do not approve, reject, or block the PR for real.

The output is only a report.

---

## SKILL.md Requirements

`SKILL.md` must include:

1. Skill purpose
2. When to use this skill
3. Inputs expected
4. Review process
5. Output format
6. Hard constraints
7. Rulebook usage
8. Insufficient context behavior
9. Rule conflict behavior
10. Examples

---

## Hard Constraints for SKILL.md

Add these exact constraints:

```text
- Do not modify code.
- Do not generate patches.
- Do not suggest implementation fixes.
- Do not invent rules.
- Do not comment without Rule ID.
- Do not guess when context is insufficient.
- Do not nitpick formatting issues.
- Do not use personal preference as a reason.
- Do not review files outside the PR unless context is required.
- Do not create inline comments for files that are not part of the PR.
```

---

## Example Invocation

Add this example to `SKILL.md`:

```text
$android-pr-reviewer

Review this Bitbucket PR diff for an Android Native Kotlin project.
Return a PR summary and inline comments only.
Do not modify code.
Do not suggest fixes.
Use the rulebook.
If context is insufficient, say Insufficient Context.
```

---

## Acceptance Criteria

The Codex-generated skill is complete only if:

- `android-pr-reviewer/SKILL.md` exists
- `references/rulebook.md` exists
- `references/output-format.md` exists
- `references/evidence-standard.md` exists
- rule files exist for all required categories
- every rule has Rule ID, Category, Priority, Description, Evidence Required, Review Action
- output format contains PR summary and inline comments
- skill explicitly says not to edit code
- skill explicitly says not to suggest fixes
- skill supports Insufficient Context
- skill supports Conflicting Rules
- skill supports Positive Findings
- naming rule exists and checks whether function/class names communicate responsibility

---

## Final Deliverable

Codex must create the full `android-pr-reviewer` skill folder with all files populated.

Do not create a minimal placeholder.
The skill must be usable immediately by Codex CLI.
