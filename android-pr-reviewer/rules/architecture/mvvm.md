# MVVM Rules

## Rule ID: MVVM-001
Category: MVVM
Priority: P1
Title: ViewModel must not hold Android View references

Description:
ViewModels must not retain View, Fragment, Activity, binding, or Context references tied to a UI lifecycle.

Evidence Required:
Changed ViewModel stores or receives a lifecycle-bound Android UI reference in a field, constructor, or long-lived callback.

Review Action:
Use BLOCK when the reference can leak UI or outlive the lifecycle. Otherwise use COMMENT.

## Rule ID: MVVM-002
Category: MVVM
Priority: P2
Title: ViewModel must expose immutable state

Description:
ViewModels should expose immutable state to UI and keep mutation internal.

Evidence Required:
Changed ViewModel exposes MutableStateFlow, MutableLiveData, mutable Compose state, or mutable collections publicly.

Review Action:
Use COMMENT. Use BLOCK when external mutation can cause a real correctness or race issue.

## Rule ID: MVVM-003
Category: MVVM
Priority: P2
Title: UI events must be handled predictably

Description:
One-off events must not be lost, replayed unexpectedly, or tied to ambiguous state.

Evidence Required:
Changed code uses LiveData, StateFlow, SharedFlow, Channel, or custom event wrappers in a way that visibly drops, replays, or duplicates events.

Review Action:
Use COMMENT unless the evidence shows a real user-visible bug; then use BLOCK.

## Rule ID: MVVM-004
Category: MVVM
Priority: P2
Title: State must not be split into inconsistent sources

Description:
Related UI state must not be split across independent mutable sources when that can produce impossible UI combinations.

Evidence Required:
Diff shows multiple mutable state holders for one logical screen state and a visible path to inconsistent combinations.

Review Action:
Use COMMENT. Use BLOCK when the inconsistency causes a real bug.
