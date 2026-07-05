# Design Pattern Rules

## Rule ID: DP-001
Category: Design Patterns
Priority: P2
Title: Do not introduce a pattern without a clear problem

Description:
Patterns should reduce complexity, coupling, or duplication. They should not add ceremony without a visible design pressure.

Evidence Required:
Changed code introduces pattern infrastructure with no visible variability, dependency inversion need, or repeated behavior.

Review Action:
Use COMMENT. Do not nitpick small local abstractions.

## Rule ID: DP-002
Category: Design Patterns
Priority: P2
Title: Singleton must not hold stateful dependencies unsafely

Description:
Singletons must not hide mutable user/session/UI state or lifecycle-bound dependencies.

Evidence Required:
Changed singleton/object stores mutable state, Context, callbacks, or session data without safe lifecycle ownership.

Review Action:
Use BLOCK when it can leak, race, or corrupt state. Otherwise use COMMENT.

## Rule ID: DP-003
Category: Design Patterns
Priority: P2
Title: Strategy, Factory, and Adapter must reduce coupling

Description:
Strategy, Factory, and Adapter patterns should isolate variation or external APIs rather than spread coupling.

Evidence Required:
Changed pattern implementation exposes concrete dependencies broadly, adds type checks that recreate coupling, or duplicates decision logic.

Review Action:
Use COMMENT.

## Rule ID: DP-004
Category: Design Patterns
Priority: P2
Title: Repository must not become a God object

Description:
Repositories should represent coherent data access boundaries, not unrelated workflows, UI decisions, and broad orchestration.

Evidence Required:
Diff adds unrelated responsibilities to a repository, especially UI decisions, analytics, navigation, or multiple domains.

Review Action:
Use COMMENT. Use BLOCK when it causes correctness, lifecycle, or transaction risk.
