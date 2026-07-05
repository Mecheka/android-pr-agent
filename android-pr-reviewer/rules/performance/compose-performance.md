# Compose Performance Rules

## Rule ID: CMP-001
Category: Compose Performance
Priority: P2
Title: Avoid unnecessary recomposition from unstable values

Description:
Composable parameters and state should avoid unnecessary instability in hot paths.

Evidence Required:
Changed Composable creates unstable objects, lambdas, or collections during composition and passes them to frequently recomposed children without memoization.

Review Action:
Use COMMENT. Use BLOCK only when evidence shows severe jank or repeated expensive work.

## Rule ID: CMP-002
Category: Compose Performance
Priority: P2
Title: Avoid side effects directly in composition

Description:
Composition must remain side-effect safe. Effects should be tied to stable keys and lifecycle-aware APIs.

Evidence Required:
Changed Composable launches work, navigates, mutates external state, or performs IO directly during composition.

Review Action:
Use BLOCK when repeated composition can duplicate work or cause incorrect behavior. Otherwise use COMMENT.

## Rule ID: CMP-003
Category: Compose Performance
Priority: P2
Title: Lazy lists must use stable item identity when state depends on identity

Description:
Lazy lists should use stable keys when item state, animations, or reordering depend on identity.

Evidence Required:
Changed LazyColumn/LazyRow displays mutable/reorderable stateful rows without stable keys.

Review Action:
Use COMMENT. Use BLOCK when it causes visible wrong state.
