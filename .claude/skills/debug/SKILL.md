---
name: debug
description: Systematically debug failures with root cause analysis before fixing. Use when the user reports a bug, error, stack trace, unexpected behavior, 500 errors, or asks to debug or investigate why something broke.
disable-model-invocation: true
---

# Debug

Find root cause before changing code. No fixes until the failure is understood and reproduced (or reliably inferred from evidence).

## Workflow

1. **Capture the symptom** — exact error message, stack trace, URL/command, inputs, and expected vs actual behavior.
2. **Reproduce** — run the failing path locally. If blocked, state what is missing (env, data, steps).
3. **Narrow** — bisect: recent commits, config, migrations, data state. Read the code path involved.
4. **Hypothesize** — one primary cause, ranked alternates. Tie each to evidence.
5. **Fix minimally** — smallest change that addresses root cause, not symptoms.
6. **Verify** — rerun the repro; run `python manage.py test` and `python manage.py check` when applicable.

## Output format

```markdown
## Symptom
[What fails and how]

## Reproduction
[Steps or "could not reproduce because …"]

## Root cause
[Why it fails — with file/line references]

## Fix
[What to change and why]

## Verification
[Commands run and results]
```

## Rules

- Do not guess. If uncertain, gather more evidence or ask one focused question.
- Do not refactor unrelated code while debugging.
- Prefer fixing the bug over adding broad error handling unless the user asks for it.
- For Django: check migrations, `.env`/DB connectivity, queryset logic, and admin vs model constraints.

If the repo has `CLAUDE.md`, follow its stack and verify commands.
