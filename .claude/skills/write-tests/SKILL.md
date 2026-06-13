---
name: write-tests
description: Add meaningful tests for new or changed behavior using the project's test runner. Use when the user asks for tests, test coverage, a repro test for a bug, or to verify behavior before/after a change.
disable-model-invocation: true
---

# Write Tests

Add tests that prove real behavior, not implementation details. Skip trivial tests that only assert the obvious.

## Workflow

1. **Scope** — identify behavior to cover: happy path, validation failures, permissions, edge cases tied to the request.
2. **Locate** — put tests in the app's `tests.py` or `tests/` package matching existing layout.
3. **Write** — use Django `TestCase`; factory-style setup inline unless the project already has factories.
4. **Run** — `python manage.py test [app.tests.TestClass]` then full suite if small.
5. **Report** — what is covered and what is intentionally out of scope.

## Django conventions (this repo)

- Runner: `python manage.py test` (no pytest unless the project adds it).
- Models: test creation, constraints, `__str__`, choices defaults, FK cascades where relevant.
- Admin: smoke-test registration only if admin behavior is part of the change.
- Views/API: when added, test status codes, auth, and response shape — not every field.

## Output format

```markdown
## Behavior covered
- ...

## Tests added
- `app.tests.TestClass.test_name` — [what it proves]

## Commands
python manage.py test ...
[pass/fail output summary]

## Gaps (if any)
- ...
```

## Rules

- One logical assertion theme per test; descriptive test names.
- Use `setUp` or fixtures only when it reduces duplication meaningfully.
- Do not mock the database for model tests unless necessary.
- Bug fixes: add a failing test first when practical, then fix.

If the repo has `CLAUDE.md`, match app boundaries and conventions.
