# Idempotency keys: the double charge

A mobile app calls `POST /payments`. The server charges the card, but the response is lost and the
app retries, so the customer pays twice.

## Problem

_(your words)_

## Reproduce

_(the failing test, once it exists)_

## Fix

_(your design and why it works)_

## Trade-offs

_(what it costs, what it doesn't cover)_

## Playground

One Postgres 17 container with two databases: `payments` (our service, [schema.sql](schema.sql))
and `provider` (the fake card provider, [provider.sql](provider.sql)).

```bash
docker compose up -d --wait                       # start; --wait blocks until healthy
docker compose exec db psql -U app -d payments    # a psql shell on our service's DB
docker compose exec db psql -U app -d provider    # ... or on the provider's DB
docker compose down -v                            # stop and wipe the data
```

The schema files load only on first start. After editing one, run `docker compose down -v` and
`docker compose up -d --wait`. If startup fails, the SQL error is in `docker compose logs db`.
While experimenting, you can also run a file in an open session with
`\i /schema/payments.sql` (or `/schema/provider.sql`).

To act out two concurrent retries, open two terminals with `psql` on the same database and
start a transaction in each (`BEGIN;`).

From the host (Python, a GUI client): `postgresql://app:app@localhost:5432/payments`.

Handy psql commands: `\dt` tables, `\d <table>` one table, `\x` expanded rows, `\timing`,
`\c provider` switch database, `\?` everything else.

## Parking lot

_(interesting things to look at later)_
