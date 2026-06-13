---
name: refactor
description: Refactor code to improve structure without changing behavior. Use when the user asks to refactor, clean up, extract, rename, or simplify code while keeping tests green.
disable-model-invocation: true
---

# Refactor

Improve structure without changing observable behavior. Refactoring is not an excuse to add features or expand scope.

## Workflow

1. **Baseline** — run `python manage.py test` and `python manage.py check`. Note current state.
2. **Define scope** — what files/modules to touch and what stays out of bounds.
3. **Small steps** — one refactor at a time; rerun tests between steps when the change is non-trivial.
4. **Preserve behavior** — same inputs produce same outputs; no API or schema changes unless explicitly requested.
5. **Final verify** — tests and check pass; summarize what moved and why.

## Safe refactor patterns

- Rename for clarity (symbol + all references).
- Extract function/method when duplication is real (3+ similar blocks or clear reuse).
- Move code to the correct app module per project boundaries.
- Simplify conditionals and remove dead code **only within the refactor scope**.

## Avoid

- Drive-by fixes in files you were not asked to refactor.
- New abstractions for one call site.
- Changing public interfaces (model fields, URL routes, admin behavior) without explicit approval.
- Big-bang rewrites — prefer incremental diffs.

## Output format

```markdown
## Goal
[What structure improves and why]

## Changes
- [file] — [what moved/renamed/simplified]

## Behavior preserved
[How you verified no behavior change]

## Verification
python manage.py test
python manage.py check
[results]
```

If the repo has `CLAUDE.md`, respect app boundaries and existing style.
