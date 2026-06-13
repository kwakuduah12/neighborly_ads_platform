---
name: pr-summary
description: Generate a clear pull request title and description from git commits and diffs. Use when the user asks for a PR summary, PR description, merge request body, or help writing what changed for reviewers.
disable-model-invocation: true
---

# PR Summary

Turn git history and diffs into a reviewer-ready PR title and body.

## Workflow

1. **Gather context**
   ```bash
   git status
   git log main...HEAD --oneline
   git diff main...HEAD
   git diff main...HEAD --stat
   ```
2. **Infer intent** — what problem this solves, not just file names touched.
3. **Draft title** — imperative, concise, matches repo commit style (e.g. `feat:`, `fix:`, `docs:`, `chore:`).
4. **Draft body** — summary, key changes, test plan, risks if any.
5. **Flag gaps** — missing tests, migrations, env changes, breaking changes.

## Output format

```markdown
## Suggested title
feat(scope): short description

## Summary
[2-4 sentences: why this change exists]

## Changes
- ...

## Test plan
- [ ] ...

## Notes for reviewers
[Optional: migrations, secrets, follow-ups]
```

## Rules

- Accurate only — do not claim tests ran unless they did.
- Call out `makemigrations` / `.env` / admin impact when the diff touches models or settings.
- Keep the summary scannable; bullets over walls of text.
- Do not include secrets or `.env` values.

If the repo has `CLAUDE.md`, align terminology with its domain model and conventions.
