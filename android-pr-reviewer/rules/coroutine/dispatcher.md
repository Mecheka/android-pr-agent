# Dispatcher Rules

## Rule ID: DSP-001
Category: Coroutine
Priority: P1
Title: Blocking work must not run on Main

Description:
Disk, database, network, bitmap decode, crypto, or other blocking work must not execute on the Main dispatcher.

Evidence Required:
Changed code performs blocking or expensive calls from Main/UI context without a dispatcher boundary.

Review Action:
Use BLOCK when ANR, jank, or user-visible stall is likely. Otherwise use COMMENT.

## Rule ID: DSP-002
Category: Coroutine
Priority: P2
Title: Dispatchers must be controlled where testability matters

Description:
Code with meaningful coroutine behavior should avoid hard-coded dispatchers when the project uses dispatcher injection or test dispatchers.

Evidence Required:
Diff hard-codes Dispatchers.IO/Default/Main in business logic while visible project convention injects dispatchers.

Review Action:
Use COMMENT. Use Insufficient Context if project convention is not visible.

## Rule ID: DSP-003
Category: Coroutine
Priority: P1
Title: Dispatcher switches must preserve thread-safety

Description:
State touched across dispatcher boundaries must be safe for concurrent access.

Evidence Required:
Changed code writes shared mutable state from multiple dispatchers without synchronization or confinement.

Review Action:
Use BLOCK when a race is visible. Otherwise use COMMENT.
