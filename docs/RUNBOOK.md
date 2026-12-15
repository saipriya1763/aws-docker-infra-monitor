# Architecture & Runbook
- **Stack:** Docker Compose (`infra-api` Flask + Gunicorn on port 5000, `infra-postgres` PostgreSQL 15 on isolated bridge network `infra-net`)
- **Backup:** `./scripts/backup_to_s3.sh` dumps PostgreSQL to gzipped SQL and uploads to Amazon S3
- **Rollback:** `./scripts/deploy_with_rollback.sh <version>` validates `/health` and reverts to the previous image tag on failure
