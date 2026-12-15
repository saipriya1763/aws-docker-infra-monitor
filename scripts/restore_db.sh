#!/usr/bin/env bash
set -euo pipefail
BACKUP_FILE="${1:?Usage: ./scripts/restore_db.sh <path_to_backup.sql.gz>}"
if [ -f .env ]; then export $(grep -v '^#' .env | xargs); fi
gunzip -c "$BACKUP_FILE" | docker exec -i infra-postgres psql -U "${DB_USER:-infraadmin}" -d "${DB_NAME:-infradb}"
echo "Database restored cleanly from $BACKUP_FILE"