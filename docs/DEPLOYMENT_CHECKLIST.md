# Deployment Checklist
- Configure `.env` from `.env.example` and verify firewall / security group rules (API port 5000 exposed as needed; PostgreSQL port 5432 kept internal).
- Run `./scripts/deploy_with_rollback.sh <version>` and confirm `GET /health` returns HTTP 200 and `GET /incidents` returns database rows.