---
name: design-doc
description: Write a concise design document for a feature or change before implementation. Use when the user asks for a design doc, technical spec, RFC, architecture write-up, or plan for how to build something.
disable-model-invocation: true
---

# Design Doc

Capture decisions before code. Scope the problem, propose an approach, and surface tradeoffs — not a novel.

## Workflow

1. **Problem** — what user or system pain this solves; what is out of scope.
2. **Context** — read relevant models, URLs, and `CLAUDE.md`; note constraints (stack, app boundaries, what exists vs stub).
3. **Options** — 2–3 approaches max; recommend one with reasons.
4. **Design** — data model, API/admin changes, flow diagram if helpful, migration impact.
5. **Risks** — edge cases, security, performance, rollout.
6. **Plan** — ordered implementation steps with verify criteria per step.

## Output format

```markdown
# [Feature name]

## Problem
[Why we're doing this]

## Goals / non-goals
- Goals: ...
- Non-goals: ...

## Proposed approach
[Recommended option and why]

## Alternatives considered
| Option | Pros | Cons |
|--------|------|------|

## Design
### Data model
...

### API / admin / UI
...

### Flow
[Optional mermaid or numbered steps]

## Migration & compatibility
...

## Risks & open questions
- ...

## Implementation plan
1. [step] → verify: ...
2. ...
```

## Rules

- Match project conventions from `CLAUDE.md` (apps, `AUTH_USER_MODEL`, etc.).
- Do not over-design for hypothetical futures.
- Flag when DRF auth, analytics, or API layers need decisions the repo has not made yet.
- Keep it scannable: bullets and tables over long prose.
