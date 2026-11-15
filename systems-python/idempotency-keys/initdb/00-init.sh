#!/bin/bash
# Runs once, on first start with an empty volume. Creates the provider database and loads
# both schema files. Any SQL error stops the container from starting (see `docker compose logs db`).
set -euo pipefail

psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "CREATE DATABASE provider"
psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d payments -f /schema/payments.sql
psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d provider -f /schema/provider.sql
