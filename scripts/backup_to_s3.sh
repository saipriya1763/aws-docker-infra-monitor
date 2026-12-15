#!/usr/bin/env bash
set -euo pipefail
if [ -f .env ]; then export $(grep -v '^#' .env | xargs); fi
TS=$(date +"%Y%m%d_%H%M%S")
FILE="/tmp/infradb_backup_${TS}.sql.gz"
docker exec infra-postgres pg_dump -U "${DB_USER:-infraadmin}" "${DB_NAME:-infradb}" | gzip > "$FILE"
aws s3 cp "$FILE" "s3://${S3_BACKUP_BUCKET}/backups/" --region "${AWS_REGION:-ap-south-1}"
rm -f "$FILE"
