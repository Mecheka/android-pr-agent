# Dependency Injection Rules

## Rule ID: DI-001
Category: Dependency Injection
Priority: P1
Title: DI scopes must not outlive lifecycle-bound dependencies

Description:
Injected objects must not keep Activity, Fragment, View, NavController, adapter, listener, or other lifecycle-bound dependencies in a longer-lived scope.

Evidence Required:
Changed Hilt, Dagger, Koin, or manual DI binding places a lifecycle-bound dependency into Singleton, application, retained, or otherwise longer-lived scope, or stores it in an object that visibly outlives the owner.

Review Action:
Use BLOCK when it can leak UI, call a destroyed owner, or corrupt user/session state. Otherwise use COMMENT.

## Rule ID: DI-002
Category: Dependency Injection
Priority: P2
Title: Inject abstractions at architectural boundaries

Description:
Code at domain, presentation, or feature boundaries should depend on project-approved abstractions instead of concrete data sources, framework services, or implementation classes.

Evidence Required:
Changed constructor, provider, or module injects a concrete dependency where existing nearby code or module convention shows an interface or boundary abstraction is expected.

Review Action:
Use COMMENT. Use BLOCK when the concrete dependency bypasses a boundary and creates correctness, lifecycle, threading, or testability risk. Use Insufficient Context if the boundary convention is not visible.

## Rule ID: DI-003
Category: Dependency Injection
Priority: P1
Title: Runtime parameters must come from the correct owner

Description:
Runtime values such as user ID, account ID, navigation arguments, SavedStateHandle values, Context, and lifecycle owners must be supplied by the component that owns their lifecycle and validity.

Evidence Required:
Changed DI provider, assisted injection factory, ViewModel factory, or module reads or caches runtime parameters from a global singleton, stale Context, static holder, or unrelated owner while the correct owner is visible.

Review Action:
Use BLOCK when stale or cross-user data, wrong navigation state, leak, or crash path is concrete. Otherwise use COMMENT.

## Rule ID: DI-004
Category: Dependency Injection
Priority: P2
Title: Manual service locators must not bypass the project DI graph

Description:
Manual service locators, global objects, and direct dependency construction should not bypass the established DI graph when the project uses Hilt, Dagger, Koin, or a visible app-level container.

Evidence Required:
Changed code introduces or expands a global provider, object registry, static accessor, or direct construction path for dependencies that existing modules provide through the project DI graph.

Review Action:
Use COMMENT. Use BLOCK when bypassing DI creates multiple instances, wrong scope, hidden mutable state, or lifecycle/testability risk.

## Rule ID: DI-005
Category: Dependency Injection
Priority: P2
Title: Test-controlled dependencies must remain injectable

Description:
Dependencies that affect threading, time, randomness, IO, networking, persistence, analytics, or feature flags should remain injectable when tests or existing DI bindings control them.

Evidence Required:
Changed code hardcodes Dispatchers, clocks, random sources, Retrofit/services, databases, repositories, analytics, or feature flags where existing DI bindings or tests show those dependencies are controlled through injection.

Review Action:
Use COMMENT. Use BLOCK when hardcoding causes nondeterministic tests, broken production configuration, wrong environment, or unhandled threading behavior.
