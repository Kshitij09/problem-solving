# systems-python

Backend micro patterns, each built to show a real failure and its fix: idempotency keys against
double charges, the transactional outbox, distributed locks, rate limiters and so on.

One directory per pattern:

```
<pattern>/
  README.md            # the problem, how to reproduce it, the fix, trade-offs
  docker-compose.yml   # whatever the pattern needs (Postgres, Redis, ...)
  schema.sql           # loaded by Compose on first start
  *.py                 # the implementation
  test_<pattern>.py    # reproduces the failure first, then proves the fix
```

```bash
cd systems-python/<pattern>
docker compose up -d
cd .. && uv run pytest <pattern>
```

Dependencies (database drivers, web frameworks) go in this directory's `pyproject.toml`:
`uv add <package>`.
