# Cancellation Rules

## Rule ID: CAN-001
Category: Coroutine
Priority: P1
Title: Coroutine cancellation must be respected

Description:
Coroutine code must not swallow CancellationException or continue long-running work after cancellation.

Evidence Required:
Changed code catches Throwable/Exception around suspend work without rethrowing or preserving cancellation semantics.

Review Action:
Use BLOCK when cancellation can be ignored in lifecycle-bound or user-triggered work. Otherwise use COMMENT.

## Rule ID: CAN-002
Category: Coroutine
Priority: P1
Title: Long-running loops must be cancellable

Description:
Long-running coroutine loops must check cancellation or call cancellable suspend functions.

Evidence Required:
Changed coroutine loop performs repeated work without cancellable suspension, isActive checks, or bounded execution.

Review Action:
Use BLOCK when it can leak CPU/work after lifecycle or caller cancellation. Otherwise use COMMENT.

## Rule ID: CAN-003
Category: Coroutine
Priority: P1
Title: Child work must remain structured

Description:
Child async work should remain tied to the parent coroutine unless long-lived ownership is explicit.

Evidence Required:
Changed suspend function creates independent scopes, launches detached children, or returns before required child work completes.

Review Action:
Use BLOCK when detached work can corrupt state, leak, or lose errors. Otherwise use COMMENT.
