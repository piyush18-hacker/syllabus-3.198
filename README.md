# eSanchalan — Developer Source Package

This repository contains the current eSanchalan frontend reference and the parallel FastAPI backend scaffold for Learning Path V6. The FastAPI backend is not yet a complete replacement for the existing Flask application; review BACKEND_INTEGRATION_BLUEPRINT.md and DEVELOPER_SHARING_AUDIT.md before extending or deploying it.

## Development installation

For a desktop/server environment, create a virtual environment and install requirements.txt. The Termux-specific profile below is provided only for the Android ARM environment used during development. Copy .env.example to a private local configuration and supply a developer-owned PostgreSQL database URL and a unique session secret. Never commit actual secrets.

## Termux / Android installation

The connected Termux device uses Python 3.14 on Android ARM. The current FastAPI source uses Pydantic 2 validators (`field_validator` / `model_validator`), so Pydantic 1 environments are incompatible. The tested Termux dependency lock uses the Termux package index for the compiled Pydantic core extension:

```sh
cd /data/data/com.termux/files/home/artifact11_prod_package/learning_path_v6_fastapi
python -m venv .venv
.venv/bin/python -m pip install --upgrade pip setuptools wheel
.venv/bin/python -m pip install -r requirements-termux.txt
```

This profile matches the verified Pydantic 2 / FastAPI stack and includes the test dependencies. System Termux Python packages are not changed. The pre-existing `.venv` created with Pydantic 1 is not compatible with the current source; do not use it for the application or tests.

Verify:
```sh
.venv/bin/python -m pip check
PYTHONPATH=. .venv/bin/python -m pytest -q tests
```

## Runtime configuration

Set these in the protected runtime; never commit secrets:
- `ESANCHALAN_DATABASE_URL`
- `ESANCHALAN_SESSION_SECRET` (at least 32 random characters)
- `ESANCHALAN_COOKIE_SECURE=true` when served over HTTPS

Then run:
```sh
.venv/bin/python -m app.main
```
Default local port is 5052. The existing Flask API on port 5051 is not replaced.

## Current implementation
- FastAPI structure, PostgreSQL connection helper and health route.
- Login ID/password authentication, scrypt hashes, SHA-256 session digests, HTTP-only cookie, CSRF, persistent throttling and password change.
- Admin-only account provisioning routes:
  - `POST /api/v1/admin/accounts/admin`
  - `POST /api/v1/admin/accounts/roster/import`
- Teacher/Student roster import creates profile + user + credential in one transaction, records audit events, and forces password change.
- One-time offline first-Admin bootstrap script: `bootstrap_first_admin.py`; it is not an HTTP endpoint.
- Legacy Gemini syllabus/learning-path/quiz/CO/CO-PO business functions are isolated in `app/ai_engine`.

## Migration and database safety
Migrations 010–014 were applied and rerun successfully on disposable clone `lpv6_integration_test_20261210`. The clone and its private dump were deleted and absence verified. Live `esanchalan_stage` was not modified; final check still showed 18 public tables, four users, two credentials, three roles, and no `users.login_id` column.

Do not point this FastAPI app at live stage until a separate approved migration and deployment plan is completed.

## Testing status — 2026-12-10
- Termux compatibility environment installed in `.venv`; `pip check` reports no broken requirements.
- 18 unit tests passed in the latest verified run.
- PostgreSQL integration suite passed all checks on the disposable restored clone, including first-Admin bootstrap, duplicate-bootstrap refusal, DB health, case-insensitive login, forced password change, Admin creation, Teacher/Student roster import, audit writes, atomic rollback on invalid FK, role-based access, session revocation, CSRF, logout and lockout.
- Additional negative tests confirmed the deferred trigger rejects Admin-with-Teacher-profile and Teacher-without-Teacher-profile; rejected transactions left no partial users.
- All six expected API routes imported and registered.
- Full production cutover, live migration and frontend end-to-end tests are not performed.

A PostgreSQL timezone warning was observed during the Termux integration run: the server's `Asia/Kolkata` timezone label was not recognized by the local PostgreSQL build, so that test connection used UTC. This did not fail the tests; review the PostgreSQL timezone configuration before production use.
