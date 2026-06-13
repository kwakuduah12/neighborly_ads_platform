---
name: read-error
description: Parse and explain an error message or stack trace — what failed, where, and likely causes. Use when the user pastes an error, traceback, linter output, or asks what an error means before fixing it.
disable-model-invocation: true
---

# Read Error

Translate errors into plain language and actionable next steps. Diagnose first; fix only if the user asks.

## Workflow

1. **Parse** — error type, message, top stack frames, innermost relevant frame.
2. **Locate** — map frames to project files (ignore site-packages unless the bug is dependency-related).
3. **Explain** — what the runtime was trying to do when it failed.
4. **Likely causes** — ranked list tied to the message (not generic guesses).
5. **Next steps** — concrete checks or fixes; escalate to debug skill if root cause needs reproduction.

## Output format

```markdown
## Error (plain English)
[One sentence]

## Where it failed
- **File:** `path:line`
- **Call context:** [function/view/command]

## What it means
[Explain the exception type and message]

## Likely causes
1. ... (most likely)
2. ...

## What to try next
- [ ] ...
```

## Common Django patterns (quick reference)

| Error | Often means |
|-------|-------------|
| `OperationalError` / connection refused | Postgres down or wrong `.env` |
| `ProgrammingError: relation does not exist` | Missing `migrate` |
| `django.db.utils.IntegrityError` | FK/unique constraint violation |
| `ImproperlyConfigured` | Settings/env misconfiguration |
| `NoReverseMatch` | URL name missing or wrong args |
| `ValidationError` | Model/form validation failed |

## Rules

- Quote the exact error line the user provided.
- Distinguish **user/config issue** vs **code bug**.
- Do not apply fixes unless asked — offer to run debug next.
- For migration errors, mention `showmigrations` and migration dependency order.

If the repo has `CLAUDE.md`, reference its env and verify commands in next steps.
