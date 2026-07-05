# Clean Architecture Rules

## Rule ID: CA-001
Category: Clean Architecture
Priority: P2
Title: UI layer must not directly access data sources

Description:
UI code must not call Retrofit services, DAOs, databases, file stores, or remote/local data sources directly when the project uses repositories or use cases.

Evidence Required:
Changed UI, Fragment, Activity, Composable, or ViewModel code directly instantiates or calls a data source, or bypasses the established domain/data boundary.

Review Action:
Use BLOCK when the violation creates correctness, lifecycle, threading, or testability risk. Otherwise use COMMENT.

## Rule ID: CA-002
Category: Clean Architecture
Priority: P2
Title: Domain layer must not depend on Android framework

Description:
Domain models, use cases, and pure business rules must not depend on Android framework types unless the project explicitly defines those as boundary abstractions.

Evidence Required:
Changed domain-layer code imports Android framework classes such as Context, Resources, Uri, Bundle, LiveData, or Parcelable without an established boundary reason.

Review Action:
Use COMMENT for architecture drift. Use BLOCK when the dependency prevents correct reuse, testing, or introduces lifecycle/context leaks.

## Rule ID: CA-003
Category: Clean Architecture
Priority: P2
Title: Repository interfaces must follow project layer convention

Description:
Repository interfaces must be placed in the layer expected by the project convention. Do not claim a violation unless the convention is visible.

Evidence Required:
Diff plus nearby package structure, module layout, or existing interfaces demonstrate the convention and the changed code violates it.

Review Action:
Use COMMENT. If convention is not visible, return Insufficient Context.

## Rule ID: CA-004
Category: Clean Architecture
Priority: P2
Title: UseCase must not mutate UI state

Description:
Use cases should express business operations and return results or streams. They must not directly mutate ViewModel/UI state.

Evidence Required:
Changed use case code writes to mutable UI state, ViewModel fields, Compose state, LiveData, or UI event channels.

Review Action:
Use BLOCK when it creates inconsistent state or lifecycle coupling. Otherwise use COMMENT.

## Rule ID: CA-005
Category: Clean Architecture
Priority: P2
Title: Data models must not leak into UI when UI models are expected

Description:
When the project separates DTO/entity/domain/UI models, UI code must not render data-layer models directly.

Evidence Required:
Diff shows UI consuming DTO/entity/data classes while existing project context shows a UI model boundary.

Review Action:
Use COMMENT. Use Insufficient Context if the expected model boundary is not visible.
