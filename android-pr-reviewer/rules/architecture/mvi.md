# MVI Rules

## Rule ID: MVI-001
Category: MVI
Priority: P2
Title: Reducer must be the single source of truth

Description:
MVI state transitions should flow through a reducer or equivalent single state mutation path.

Evidence Required:
Changed MVI code mutates state outside the reducer or creates parallel mutation paths for the same state.

Review Action:
Use COMMENT. Use BLOCK when state can become inconsistent or events can be processed out of order.

## Rule ID: MVI-002
Category: MVI
Priority: P2
Title: State mutation must be deterministic

Description:
Reducers must produce deterministic state from previous state and action. Side effects should not be hidden inside pure state mutation.

Evidence Required:
Changed reducer performs IO, launches coroutines, reads time/random/global mutable state, or triggers navigation/effects directly.

Review Action:
Use COMMENT unless the behavior creates a concrete bug; then use BLOCK.

## Rule ID: MVI-003
Category: MVI
Priority: P2
Title: State should not be split into conflicting stores

Description:
MVI screen state should not be split across separate stores when a single screen invariant depends on both.

Evidence Required:
Diff shows multiple stores/state flows for one screen state and a visible inconsistent transition or stale read.

Review Action:
Use COMMENT. Use BLOCK for user-visible incorrect state.
