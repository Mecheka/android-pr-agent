# Android Bug Pattern Rules

## Rule ID: BUG-001
Category: Bug Pattern
Priority: P1
Title: Nullability contracts must be respected

Description:
Kotlin nullable and platform types must be handled according to their real runtime contract.

Evidence Required:
Changed code uses `!!`, unsafe casts, or unchecked platform values where null is possible from visible API behavior.

Review Action:
Use BLOCK when a crash path is concrete. Otherwise use COMMENT.

## Rule ID: BUG-002
Category: Bug Pattern
Priority: P1
Title: Expected failures need handling

Description:
Network, database, parsing, permission, and file operations that can fail in normal use need visible failure handling where state depends on them.

Evidence Required:
Changed code calls fallible APIs without handling errors, and failure would crash, lose state, or leave incorrect UI.

Review Action:
Use BLOCK for crash/data loss/incorrect state. Otherwise use COMMENT.

## Rule ID: BUG-003
Category: Bug Pattern
Priority: P1
Title: State restoration must preserve user-visible state

Description:
Android screens must preserve required state across recreation when the user-visible flow depends on it.

Evidence Required:
Changed code stores critical state only in view instance/local variables and recreation path is visible.

Review Action:
Use BLOCK when data loss or broken flow is concrete. Otherwise use COMMENT.

## Rule ID: BUG-004
Category: Bug Pattern
Priority: P1
Title: Conditional branches must remain reachable

Description:
Branch conditions in `when`, `if`, and guard chains must not overlap so that a later branch can never be selected. Treat an unreachable branch as a defect rather than redundancy, because the compiler does not report it.

Evidence Required:
Changed conditions are provable complements or supersets of each other from the diff alone, such as `A` followed by `!A`, or a broad condition placed before a narrower one, and a later branch in the same chain is therefore never selected.

Review Action:
Use BLOCK when the unreachable branch governs entitlement, access control, permission, or user-visible state. Otherwise use COMMENT.
