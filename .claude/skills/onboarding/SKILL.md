---
name: onboarding
description: Orient a new developer or agent to the repository — setup, architecture, and first commands. Use when the user asks how to get started, set up the project, run the app, or understand the codebase structure.
disable-model-invocation: true
---

# Onboarding

Get someone from zero to a working dev environment and mental model of the repo.

## Workflow

1. **Read project docs** — `CLAUDE.md`, `README.md`, `requirements.txt`, `config/settings.py` (in that order if present).
2. **Check prerequisites** — Python version, PostgreSQL, `.env` variables, virtualenv.
3. **Run setup** — execute or document the exact commands; report failures with fixes.
4. **Explain architecture** — apps, main models, what is built vs stubbed.
5. **First success path** — one verifiable milestone (e.g. `migrate` + `runserver` + admin loads, or tests pass).

## Setup sequence (this repo)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# configure .env: DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
python manage.py migrate
python manage.py createsuperuser   # optional
python manage.py runserver
python manage.py check
python manage.py test
```

Admin: http://127.0.0.1:8000/admin/

## Output format

```markdown
## Prerequisites
- ...

## Setup steps
1. ...

## Architecture (60-second version)
[Apps, data flow, what's not built yet]

## Verify it works
[Commands and expected outcome]

## Common pitfalls
- Missing `.env` / DB not running
- Forgot `migrate` after pulling model changes
```

## Rules

- Prefer commands from `CLAUDE.md` when it exists; do not invent tooling the repo does not use.
- Never print or commit secrets; reference `.env` keys by name only.
- If setup fails, switch to debug mode: symptom → cause → fix.
