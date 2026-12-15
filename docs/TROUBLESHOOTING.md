# Troubleshooting Guide
- HTTP 500 on `/health`: check failure simulation toggle (`POST /simulate-failure`).
- HTTP 503 on `/health`: inspect `docker compose ps` and `docker logs infra-postgres` for database connectivity or credential issues.
- Failed deployment: review `./scripts/deploy_with_rollback.sh` output and container logs (`docker logs infra-api`).