# Memory Rules

## Rule ID: MEM-001
Category: Memory
Priority: P1
Title: Avoid lifecycle reference leaks

Description:
Long-lived objects must not retain Activity, Fragment, View, binding, or lifecycle-bound Context references.

Evidence Required:
Changed singleton, ViewModel, repository, static object, callback, or coroutine stores lifecycle-bound references.

Review Action:
Use BLOCK when the retained reference can outlive the lifecycle.

## Rule ID: MEM-002
Category: Memory
Priority: P2
Title: Large bitmaps must be loaded with size control

Description:
Bitmap/image loading must account for target size, caching, and memory pressure.

Evidence Required:
Changed code decodes or loads large images without bounds, sampling, library sizing, or target constraints.

Review Action:
Use COMMENT. Use BLOCK when OOM risk is concrete.

## Rule ID: MEM-003
Category: Memory
Priority: P2
Title: Avoid repeated allocation in hot paths

Description:
Hot rendering, scrolling, mapping, or animation paths should avoid repeated avoidable allocations.

Evidence Required:
Diff shows allocation-heavy objects created inside frequently repeated paths.

Review Action:
Use COMMENT unless the allocation creates a clear performance regression.
