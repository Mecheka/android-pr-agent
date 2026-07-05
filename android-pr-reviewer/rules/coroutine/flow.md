# Flow Rules

## Rule ID: FLW-001
Category: Coroutine
Priority: P1
Title: Flow collection in UI must be lifecycle-aware

Description:
UI Flow collection must be tied to lifecycle using repeatOnLifecycle, collectAsStateWithLifecycle, or equivalent.

Evidence Required:
Changed Fragment, Activity, or Composable collects Flow without lifecycle awareness.

Review Action:
Use BLOCK when collection can continue while UI is stopped/destroyed. Otherwise use COMMENT.

## Rule ID: FLW-002
Category: Coroutine
Priority: P2
Title: StateFlow exposed to UI must be stable and immutable

Description:
Public UI state streams should not expose mutable flows or mutable nested collections that consumers can change.

Evidence Required:
Changed API exposes MutableStateFlow, MutableSharedFlow, or mutable collections as state.

Review Action:
Use COMMENT. Use BLOCK when external mutation creates a concrete bug.

## Rule ID: FLW-003
Category: Coroutine
Priority: P1
Title: Flow operators must not hide unhandled failures

Description:
Expected failures in Flow chains must be handled where the user experience or state depends on them.

Evidence Required:
Changed Flow pipeline performs network/database/IO work with no error handling, and failure is expected in normal operation.

Review Action:
Use BLOCK when failure crashes or leaves incorrect state. Otherwise use COMMENT.
