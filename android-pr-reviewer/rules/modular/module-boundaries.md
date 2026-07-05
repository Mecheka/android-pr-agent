# Module Boundary Rules

## Rule ID: MOD-001
Category: Modular Architecture
Priority: P2
Title: Feature modules must not depend on unrelated feature modules

Description:
Feature modules should communicate through public contracts, navigation contracts, or shared domain abstractions rather than directly depending on unrelated features.

Evidence Required:
Changed Gradle/module dependency or imports show a feature module referencing an unrelated feature module, and module ownership is visible.

Review Action:
Use COMMENT. Use BLOCK when the dependency creates circular risk, binary coupling, or blocks independent delivery.

## Rule ID: MOD-002
Category: Modular Architecture
Priority: P2
Title: Shared modules must not become dumping grounds

Description:
Shared modules should contain stable, intentionally shared APIs, not feature-specific logic or unrelated utilities.

Evidence Required:
Diff adds feature-specific behavior, UI, domain workflows, or unrelated helpers to a shared/common/core module.

Review Action:
Use COMMENT. Use Insufficient Context if shared-module purpose is not visible.

## Rule ID: MOD-003
Category: Modular Architecture
Priority: P2
Title: Public module APIs must be intentional

Description:
Cross-module APIs should expose stable contracts and hide internal implementation details.

Evidence Required:
Changed code exposes internal models, implementation classes, mutable state, or unstable data-layer types across module boundaries.

Review Action:
Use COMMENT. Use BLOCK when the API leak causes real coupling or correctness risk.
