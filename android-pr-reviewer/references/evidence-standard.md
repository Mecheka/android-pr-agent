# Evidence Standard

Every issue must include:

- File.
- Line number or line range.
- Severity: `BLOCKER` or `COMMENT`.
- Category.
- Internal Rule ID. Use it to validate the finding, but do not show it in the visible report or posted review comment.
- Evidence from the diff or changed file.
- Reason the evidence violates the rule.
- Impact on production correctness, maintainability, performance, lifecycle, concurrency, or architecture.
- Confidence: `High`, `Medium`, or `Low`.

Use `BLOCKER` only when confidence is High or Medium-High and the impact is meaningful. If confidence is Low, do not make a finding; add `Insufficient Context`.

Evidence must be concrete. Do not infer hidden runtime behavior, project conventions, module ownership, or call paths unless they are visible in the provided context.

If evidence suggests a risk but no approved loaded rule supports it, do not make a finding. Treat it as a Rule Gap Candidate only when the user explicitly enabled Rule Gap Scan; otherwise leave it out of the review.
