# Thread-Safety Rules

## Rule ID: THR-001
Category: Thread Safety
Priority: P1
Title: Shared mutable state must be synchronized or confined

Description:
Mutable state accessed from multiple threads or coroutine dispatchers must be protected, immutable, or confined to one thread.

Evidence Required:
Changed code reads/writes mutable shared state across callbacks, dispatchers, or threads without synchronization/confinement.

Review Action:
Use BLOCK when a race can cause incorrect behavior. Otherwise use COMMENT.

## Rule ID: THR-002
Category: Thread Safety
Priority: P1
Title: UI state must be updated on the UI thread

Description:
Android UI state and view operations must run on the main thread.

Evidence Required:
Changed background callback/coroutine/thread updates views, adapters, LiveData value, or Compose mutable state without main-thread confinement.

Review Action:
Use BLOCK when a crash or incorrect UI update is concrete.

## Rule ID: THR-003
Category: Thread Safety
Priority: P1
Title: Race conditions in state transitions must be prevented

Description:
Concurrent events must not produce lost updates or out-of-order state transitions.

Evidence Required:
Diff shows non-atomic read-modify-write on shared state from concurrent sources or multiple async paths.

Review Action:
Use BLOCK for visible lost-update or stale-state bugs. Otherwise use COMMENT.
