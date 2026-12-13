---
title: Adding a connector
order: 80
---

A connector gives the engine an ibis backend to run a compiled pipeline against. This page explains the pattern in `nakhoda/connectors/` so you can add one, and states plainly where it fits: connectors belong to the retained ibis path, which production does not use.

## Read this first: where connectors run

Production questions (Ask, verified queries, template dashboards) run through `insights_bridge`, which builds a stock **Insights Query v3** and executes it with Insights' own data-source machinery. A new data source for those questions is added in **Insights**, not here. See [Architecture](architecture.md).

No production module imports `nakhoda.connectors`. Its users are the engine's ibis executor (`engine/pipeline.py`), the permission policy (`engine/permissions.py`), the benchmark harness (`nakhoda/bench/`) and the tests. Add a connector when you need the benchmark or the ibis executor to run against a new backend.

## What exists

| File | Function | Backend |
|---|---|---|
| `frappe_db.py` | `get_frappedb_connection`, `get_sitedb_connection`, `get_frappedb_table_links`, `get_primary_data_source`, `is_frappe_db` | A Frappe site's database (this site or an external one). |
| `mariadb.py` | `get_mariadb_connection` | MariaDB / MySQL. |
| `postgresql.py` | `get_postgres_connection` | PostgreSQL. |
| `sqlite.py` | `get_sqlite_connection` | A SQLite file under the site's private files. |
| `duckdb.py` | `get_duckdb_connection`, `get_local_duckdb_connection` | DuckDB. |
| `clickhouse.py` | `get_clickhouse_connection` | ClickHouse. |

Most were ported from Insights' `insights_data_source_v3/connectors/*` with known defects fixed (the module docstrings say which). Nakhoda's rule is to study the architecture and write the code fresh; see [Repository rules](contributing.md).

## The pattern

A connector module exposes one function, `get_<name>_connection(data_source)`, that takes a data source document (or any object with the same attributes) and returns an **ibis backend**. Example, from `sqlite.py`:

```python
def get_sqlite_connection(data_source):
	path = os.path.join(
		os.path.realpath(get_files_path(is_private=1)),
		f"{data_source.database_name}.sqlite",
	)
	return ibis.sqlite.connect(path)
```

Conventions the existing modules follow:

- Use the backend's explicit ibis constructor (`ibis.sqlite.connect`, `ibis.postgres.connect`) rather than `ibis.connect(uri)` guessing from a string, except where a stored connection string is the point (Postgres accepts one).
- Pass absolute paths. A relative path resolves against the worker's current directory, which differs between a web request and a background job.
- Read secrets with `data_source.get_password("password", raise_exception=False)`. Never put a password in a log line or an error message.
- Treat an untouched `Int` field's `0` as "unset" and fall back to the backend's default port (for example `DEFAULT_PORT = 5432`).
- Do not give the connection more authority than the caller has. The site connection uses the ordinary Frappe database user; permission is applied above it.

## Wrapping it: `Connector`

The engine does not use a bare backend. `connectors.Connector` is a frozen dataclass:

| Field or method | Meaning |
|---|---|
| `backend` | The ibis backend. |
| `identity` | A string that names **which data** this is. It goes into the cache key. Two connectors that could return different rows for the same SQL must have different identities (for example `site:<site>` or `duckdb:<path>`), or a cache could serve one tenant's rows to another. |
| `describes_doctypes` | `True` (default) when the tables are this site's DocTypes, so `tabDocPerm` rules mean something there. `False` for a foreign schema. `engine.permissions.for_connector` reads it to choose the policy rather than guessing from table names. |
| `resolve(table)` | The **unfiltered** table. Not for callers; wrap it in `for_connector`. |
| `execute(expr)` | Run an ibis expression and return a pandas frame. |
| `sql(expr)` | The SQL text, in the backend's `dialect`. |

Add a factory next to `site_db()` and `warehouse(path)` in `connectors/__init__.py` that builds the `Connector` with the right `identity`:

```python
def reporting_replica() -> Connector:
	return Connector(backend=get_postgres_connection(...), identity="pg:reporting", describes_doctypes=False)
```

`site_db()` caches its connector on `frappe.local.nakhoda_site_db` for the life of the request, because a connection costs a handshake and one analysis touches several tables. Do the same for a factory that is called repeatedly.

## Checklist

1. Add `connectors/<name>.py` with `get_<name>_connection`, and export it in `__all__`.
2. Add a factory returning a `Connector` with a truthful `identity` and `describes_doctypes`.
3. Add a test that builds a tiny table and runs a pipeline from `tests/gold_pipelines.py` against it (see [Testing](testing.md)). The no-site tests run without a Frappe site.
4. Run the clean-room test. A connector ported from Insights is the likeliest thing to trip it.
5. Do not add `frappe.db.sql`; `CONSTRAINTS.md` forbids it in `nakhoda/`.
