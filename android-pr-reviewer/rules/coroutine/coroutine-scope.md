# Coroutine Scope Rules

## Rule ID: COR-001
Category: Coroutine
Priority: P1
Title: Avoid GlobalScope

Description:
GlobalScope creates unstructured work that can outlive lifecycle, caller ownership, and cancellation boundaries.

Evidence Required:
Changed code launches async work with GlobalScope or an equivalent app-wide unmanaged scope without explicit long-lived ownership.

Review Action:
Use BLOCK when work touches UI, user data, lifecycle-bound resources, or repeated calls. Otherwise use COMMENT.

## Rule ID: COR-002
Category: Coroutine
Priority: P1
Title: Use lifecycle-aware scopes for UI work

Description:
UI-related coroutine work must be tied to viewModelScope, lifecycleScope, repeatOnLifecycle, or another visible lifecycle owner.

Evidence Required:
Changed UI or ViewModel code launches work in an unmanaged CoroutineScope or manually created scope without cancellation.

Review Action:
Use BLOCK when the work can outlive the UI or leak resources. Otherwise use COMMENT.

## Rule ID: COR-003
Category: Coroutine
Priority: P1
Title: Avoid unjustified fire-and-forget work

Description:
Fire-and-forget coroutines must have visible ownership, error handling, and cancellation behavior.

Evidence Required:
Changed code launches a coroutine and ignores Job/result/errors where failure or cancellation matters.

Review Action:
Use BLOCK when failure can lose data, corrupt state, or crash. Otherwise use COMMENT.
