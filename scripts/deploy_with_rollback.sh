#!/usr/bin/env bash
set -euo pipefail
NEW_VER="${1:?Specify version e.g. v1.1}"
PREV_VER=$(grep '^APP_VERSION=' .env | cut -d '=' -f2 || echo "v1.0")
APP_VERSION="$NEW_VER" docker compose up -d --build web
sleep 10
STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:5000/health || echo "000")
if [ "$STATUS" -eq 200 ]; then
  sed -i "s/^APP_VERSION=.*/APP_VERSION=$NEW_VER/" .env
  echo "Healthy v$NEW_VER"
else
  APP_VERSION="$PREV_VER" docker compose up -d --no-build web
  echo "Rolled back to $PREV_VER"
  exit 1
fi
