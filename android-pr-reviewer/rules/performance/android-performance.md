# Android Performance Rules

## Rule ID: PERF-001
Category: Performance
Priority: P2
Title: Avoid expensive work on Main thread

Description:
Parsing, sorting large lists, bitmap decode, database queries, network calls, and heavy mapping should not run on the UI thread.

Evidence Required:
Changed UI/Main-context code performs clearly expensive work synchronously.

Review Action:
Use BLOCK for likely ANR/jank regressions. Otherwise use COMMENT.

## Rule ID: PERF-002
Category: Performance
Priority: P2
Title: Avoid inefficient list rendering

Description:
RecyclerView, LazyColumn, and adapter code should not do repeated expensive work during binding/composition.

Evidence Required:
Changed item rendering code performs allocation-heavy, IO, parsing, filtering, or repeated lookup work per item.

Review Action:
Use COMMENT. Use BLOCK when the regression is severe or on a hot path.

## Rule ID: PERF-003
Category: Performance
Priority: P2
Title: Avoid unnecessary network or database calls in UI rendering path

Description:
Rendering code must not trigger repeated network/database work from bind, compose, draw, or getter paths.

Evidence Required:
Diff shows UI rendering path directly calling repository/data source or triggering repeated load without stable keying.

Review Action:
Use BLOCK for repeated user-visible performance or correctness impact. Otherwise use COMMENT.
