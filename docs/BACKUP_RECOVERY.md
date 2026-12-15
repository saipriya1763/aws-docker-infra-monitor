# Backup & Recovery
- Backup: `./scripts/backup_to_s3.sh` runs `pg_dump`, compresses with `gzip`, and uploads to S3 (`s3://<S3_BACKUP_BUCKET>/backups/`).
- Restore: `./scripts/restore_db.sh <backup.sql.gz>` restores PostgreSQL from a compressed SQL dump.