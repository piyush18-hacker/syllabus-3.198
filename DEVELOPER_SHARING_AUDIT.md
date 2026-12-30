# Public repository packaging record

Date: 2026-12-30

## Contents

The repository includes a curated Syllabus 3.19 source archive and key entry files. The archive contains the FastAPI application, current frontend, selected tests, PostgreSQL migration files, dependency manifests, Common PO JSON reference, and project implementation documentation.

## Exclusions

- .env and all real secrets, credentials, API keys, session tokens, and private keys.
- Real student/staff records, roster exports, private database dumps, backups, and data migration exports.
- Private uploaded study materials and runtime storage.
- Logs, virtual environments, caches, bytecode, and editor backup files.
- Environment-specific database smoke/integration scripts.
- Legacy deep-extraction inventory and the reference HTML file containing contact strings.

## Limitations

- This is a development source package, not a production-ready deployment bundle.
- Migrations must be reviewed and tested on a disposable database; do not blindly apply them to a shared or production database.
- Termux dependencies are platform-specific; desktop/server compatibility needs independent validation.
- No license has been selected. No reuse or redistribution rights should be inferred.
- No hosting or deployment was performed.

## Packaging checks

- Confirmed the repository is public and the connected account has push permission.
- Confirmed the source directory on the connected Termux device.
- Excluded .env, local backups, storage uploads, secure exports, logs, caches, virtual environments, and environment-specific smoke/integration scripts.
- A preliminary pattern scan was performed. It is not a guarantee that every possible secret or personal-data pattern has been found.
- No application code, database, service, or local environment configuration was modified for this upload.