# Readability Rules

## Rule ID: READ-001
Category: Readability
Priority: P3
Title: Function body should expose a clear sequence of work

Description:
Changed functions should be easy to follow from top to bottom. A function becomes hard to understand when it combines too many phases in one block, especially guard logic, one-shot flags, coroutine launching, Flow operators, error handling, domain-to-UI mapping, and UI state mutation without clear separation.

Evidence Required:
Changed function body visibly combines at least four distinct phases or concerns in one continuous block, and understanding the behavior requires tracking nested lambdas, mutable flags, and state updates together. The concern must be about code structure and readability, not only the function name.

Review Action:
Use COMMENT. Do not comment when the function is short, has a single obvious flow, or the combined operations are required to preserve atomic behavior.
