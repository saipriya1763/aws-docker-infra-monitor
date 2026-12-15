test "$STATUS" -eq 200 && echo "Healthy v$NEW_VER" || (docker compose up -d --no-build web && exit 1)
