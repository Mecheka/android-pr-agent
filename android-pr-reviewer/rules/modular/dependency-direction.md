# Dependency Direction Rules

## Rule ID: DEP-001
Category: Modular Architecture
Priority: P2
Title: Dependency direction must remain stable

Description:
Dependencies must point according to the project's established architecture direction, such as app to feature, feature to domain, and data to domain abstractions where applicable.

Evidence Required:
Diff plus module graph, Gradle files, or imports show a new dependency opposite to the established direction.

Review Action:
Use COMMENT. Use BLOCK when the reversed dependency breaks build isolation or creates serious coupling.

## Rule ID: DEP-002
Category: Modular Architecture
Priority: P2
Title: Circular dependencies are not allowed

Description:
Module or package cycles make builds, ownership, and architecture boundaries unstable.

Evidence Required:
Changed dependency declarations or imports create a visible cycle, or the provided dependency graph shows the cycle.

Review Action:
Use BLOCK.

## Rule ID: DEP-003
Category: Modular Architecture
Priority: P2
Title: Dependency graph claims require graph evidence

Description:
Do not claim module direction or circular dependency violations from a single import when the module graph is unavailable.

Evidence Required:
Gradle dependency declarations, module graph, build files, or enough package/module context to prove the direction.

Review Action:
Use Insufficient Context when graph evidence is missing.
