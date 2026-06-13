# CLAUDE.md

## What this project is

Django backend for a neighborhood ad platform. Advertisers (`users.User`) own **Campaigns** with budgets and **AdCreatives**; **Impressions** and **Clicks** are recorded per creative. Early stage: models + Django admin only. No API routes, serializers, or analytics logic yet (`analytics` is a stub).

## Tech stack

- **Language:** Python 3.13
- **Framework:** Django 6.0.2, Django REST Framework 3.16.1 (installed, not wired)
- **Database:** PostgreSQL (`psycopg` 3), config via `.env` + `python-dotenv`
- **Auth:** `users.User` (`AbstractUser` + `role`: `ADMIN` | `ADVERTISER`). DRF `DEFAULT_AUTHENTICATION_CLASSES` and `DEFAULT_PERMISSION_CLASSES` are empty.
- **Package manager:** pip, `requirements.txt`, venv at `.venv/`
- **Testing:** `python manage.py test` (scaffold tests only). No pytest/ruff/black.

## Architecture

```
users.User ──< campaigns.Campaign ──< campaigns.AdCreative ──< tracking.Impression
                                                          └──< tracking.Click
analytics/   (empty — reserved for reporting/aggregates)
```

| App | Responsibility |
|-----|----------------|
| `config/` | Settings, root URLs (`/admin/` only) |
| `users/` | Custom user model + admin |
| `campaigns/` | Campaign lifecycle, ad creatives |
| `tracking/` | Impression/click events |
| `analytics/` | Placeholder |

**Campaign status:** `DRAFT` → `ACTIVE` → `PAUSED` → `COMPLETED` (default `DRAFT`).

**Not built:** REST endpoints, view logic (all `views.py` are stubs), analytics models, production settings.

## Environment

Copy `.env.example` to `.env` and fill in values. Never commit `.env`.

```
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=
```

`SECRET_KEY` is hardcoded in `config/settings.py` — dev only; move to env before production.

## How to run

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then edit DB credentials
python manage.py makemigrations   # after model changes
python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
python manage.py test
python manage.py check
```

Admin: http://127.0.0.1:8000/admin/

## Conventions

- FK to users: `settings.AUTH_USER_MODEL` / `"users.User"`.
- Enums: inner `TextChoices` classes on models.
- FKs: always set `related_name`; add `Meta.indexes` for query-heavy fields (see `campaigns`, `tracking`).
- Admin: register models in each app's `admin.py` with `list_display` / `list_filter` / `search_fields`.
- App boundaries: campaign data in `campaigns/`, events in `tracking/`, reporting in `analytics/`.
- New models → `makemigrations` + `migrate`. Don't commit `.env`.

## Agent norms

- Ask before assuming; surface tradeoffs; prefer the simplest change that meets the request.
- Surgical diffs only — no drive-by refactors or speculative features.
- Match existing style; clean up orphans your change creates, not pre-existing dead code.
- Define verify steps (`migrate`, `test`, `check`) before multi-step work.

## Skill routing

When the request matches a skill below, read and follow `.claude/skills/<name>/SKILL.md` before improvising. When in doubt, invoke the closest skill.

| Trigger | Skill | Path |
|---------|-------|------|
| Setup, "how do I run this", first time in repo | `onboarding` | `.claude/skills/onboarding/SKILL.md` |
| "How does X work", architecture walkthrough | `explain-codebase` | `.claude/skills/explain-codebase/SKILL.md` |
| Feature plan, RFC, design before coding | `design-doc` | `.claude/skills/design-doc/SKILL.md` |
| Pasted error / traceback / "what does this mean" | `read-error` | `.claude/skills/read-error/SKILL.md` |
| Bug, broken behavior, "fix this", investigate | `debug` | `.claude/skills/debug/SKILL.md` |
| Add tests, coverage, repro test | `write-tests` | `.claude/skills/write-tests/SKILL.md` |
| Refactor, cleanup, extract, rename | `refactor` | `.claude/skills/refactor/SKILL.md` |
| Refactor with weak/no tests, "safely", high risk | `refactor-safely` | `.claude/skills/refactor-safely/SKILL.md` |
| PR description, summarize branch for review | `pr-summary` | `.claude/skills/pr-summary/SKILL.md` |

**Disambiguation**

- `read-error` explains; `debug` reproduces, finds root cause, and fixes.
- `refactor` for small, low-risk changes; `refactor-safely` when tests are missing or the area is sensitive.
- `design-doc` before building; `explain-codebase` for understanding what exists.

**Personal skill (global, not in repo):** code review on diffs → `~/.cursor/skills/code-review/SKILL.md` when the user asks for a PR/code review.
