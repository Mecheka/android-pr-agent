# Naming Rules

## Rule ID: NAM-001
Category: Naming
Priority: P3
Title: Function and class names must communicate responsibility

Description:
Function and class names must clearly communicate their responsibility and behavior. A reviewer should be able to understand the intent without opening the implementation.

Violation examples:
- `doWork()`
- `process()`
- `handle()`
- `execute()` when the actual responsibility is specific
- Manager classes with unclear ownership

Evidence Required:
Changed function or class name is generic or misleading, and the surrounding signature/body in the diff shows a more specific responsibility than the name communicates.

Review Action:
Use COMMENT unless the unclear naming hides multiple responsibilities or contributes to a real bug.
