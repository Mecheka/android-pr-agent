# Lifecycle Rules

## Rule ID: LFC-001
Category: Lifecycle
Priority: P1
Title: Observe with the correct lifecycle owner

Description:
Fragments must use viewLifecycleOwner for view-bound observation and cleanup.

Evidence Required:
Changed Fragment code observes LiveData/Flow/callbacks with the Fragment lifecycle while updating views or bindings.

Review Action:
Use BLOCK when it can update destroyed views or leak bindings. Otherwise use COMMENT.

## Rule ID: LFC-002
Category: Lifecycle
Priority: P1
Title: Bindings and callbacks must be cleared according to lifecycle

Description:
View bindings, adapters, listeners, and callbacks tied to a view lifecycle must be cleared when the view is destroyed.

Evidence Required:
Changed Fragment/View code stores view-bound objects without visible cleanup.

Review Action:
Use BLOCK when leak or stale callback path is concrete. Otherwise use COMMENT.

## Rule ID: LFC-003
Category: Lifecycle
Priority: P1
Title: Lifecycle ownership must match work ownership

Description:
Work started by a screen must not outlive the screen unless long-lived ownership is explicit.

Evidence Required:
Changed code starts timers, callbacks, coroutines, receivers, or listeners without matching stop/unregister/cancel behavior.

Review Action:
Use BLOCK when it can leak, duplicate events, or update inactive UI.
