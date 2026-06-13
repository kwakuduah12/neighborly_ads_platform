---
name: explain-codebase
description: Explain how the repository is structured and how code flows for a given area. Use when the user asks how something works, what a module does, architecture overview, or to walk through the codebase.
disable-model-invocation: true
---

# Explain Codebase

Teach how the repo works using evidence from the code — not guesses from memory.

## Workflow

1. **Scope** — what the user wants understood (whole repo, one app, one feature, one error path).
2. **Read** — models, views, urls, admin, settings, migrations as needed; start from entry points.
3. **Map** — apps, dependencies, data flow, what is implemented vs stub.
4. **Explain** — bottom-up or request-driven; use code citations for non-obvious claims.
5. **Gaps** — call out missing pieces (unwired DRF, empty tests, placeholder apps).

## Output format

```markdown
## Scope
[What this explanation covers]

## Big picture
[1 short paragraph + optional diagram]

## Key pieces
### [App or module]
- **Purpose:** ...
- **Main types:** ...
- **Entry points:** ...

## Data flow
[Request/event → layers → persistence]

## Related files
- `path` — [role]

## Not built yet
- ...
```

## Rules

- Read files before explaining; cite paths and symbols.
- Prefer plain language; define project-specific terms once.
- Do not invent endpoints, models, or behavior that are not in the repo.
- For Django: trace from `urls.py` → views → models → admin when relevant.

If `CLAUDE.md` exists, align with its architecture section and note any drift from the code.
