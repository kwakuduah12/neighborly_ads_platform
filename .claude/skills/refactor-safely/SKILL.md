---
name: refactor-safely
description: Refactor with extra safety checks — baseline tests, incremental steps, and verification after each step. Use when refactoring sensitive code, legacy areas without tests, or when the user asks to refactor safely or without breaking behavior.
disable-model-invocation: true
---

# Refactor Safely

Same goal as refactor: better structure, same behavior. Stricter process when mistakes are costly or test coverage is thin.

## Preconditions

Before editing:

```bash
python manage.py check
python manage.py test
git status   # clean or user-aware of uncommitted work
```

If tests are missing for the area being refactored, **add minimal characterization tests first** (invoke write-tests mindset) or explicitly warn and proceed in smaller steps.

## Workflow

1. **Inventory** — list files/symbols to change; define explicit out-of-scope files.
2. **Safety net** — ensure check passes; add/run tests covering current behavior.
3. **One change per step** — rename, extract, or move — not all at once.
4. **Verify each step** — `python manage.py test [target]` + `check` after every logical step.
5. **Stop conditions** — if tests fail and cause is unclear, revert the last step and narrow scope.
6. **Summary** — what changed, what was verified, what remains risky.

## Allowed

- Mechanical renames with full reference updates.
- Extract method/function with identical inputs/outputs.
- Move code between modules in the same app when imports are updated.
- Move between apps only when user approves boundary change.

## Not allowed without explicit approval

- Model/schema changes bundled with "refactor".
- Behavior changes disguised as cleanup.
- Deleting code that might be used (grep callers first).
- Large multi-file rewrites in one commit.

## Output format

```markdown
## Scope
[in / out]

## Baseline
check: [pass/fail]
test: [pass/fail/none — list gaps]

## Steps
1. [change] → verify: [result]
2. ...

## Final verification
[test + check output]

## Residual risk
[anything still untested]
```

If the repo has `CLAUDE.md`, respect app boundaries and existing style. Prefer `refactor` skill for small, obvious cleanups; use this skill when the user wants extra caution.
