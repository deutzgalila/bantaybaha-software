#!/usr/bin/env bash
# Create a private local .env with generated secrets. Never commit the result.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -f .env ]; then
  echo ".env already exists — leaving it untouched."
  exit 0
fi

DB_PASSWORD="$(openssl rand -hex 16)"
JWT_SECRET="$(openssl rand -hex 32)"

sed \
  -e "s|CHANGE_ME_LOCAL_DB_PASSWORD|${DB_PASSWORD}|g" \
  -e "s|CHANGE_ME_GENERATE_RANDOM_32_BYTE_SECRET|${JWT_SECRET}|g" \
  .env.example > .env

chmod 600 .env
echo "Wrote .env with generated database password and JWT secret."
