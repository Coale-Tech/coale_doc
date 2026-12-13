---
title: Warehouse and DuckDB
order: 60
---

By default the intelligence dashboards read straight from MariaDB. A large ledger makes those queries slow, so Nakhoda can instead keep a read-only DuckDB copy of the tables the dashboards read and answer from that. This page covers how the copy is built, when it is trusted, and what to do when it is stale or fails. The code is `nakhoda/intelligence/warehouse.py` and `nakhoda/api/warehouse.py`; the design notes are in `docs/duckdb-engine.md`.

The setting is **Query engine** in **Nakhoda Intelligence Settings** (`query_engine`: `MariaDB` or `DuckDB`, default `MariaDB`), with **Maximum copy age** (`warehouse_max_age_hours`, default 26).

## What is copied

The registry of tables is derived from the source: an AST scan of every `t("<DocType>")`, `_t(...)` and `.table("tab...")` call in `intelligence/**` and `api/intelligence/**`, plus the tables the permission layer reads (`permissions.permission_tables`). `tabGL Entry` is required.

## How a sync runs

1. `warehouse.refresh` (cron, midnight) or **Rebuild** enqueues `warehouse.sync` on `long` (see [Queues and workers](queues-and-workers.md)). `refresh` does nothing unless `query_engine` is `DuckDB`.
2. The sync takes the file lock. If one is held, it returns `{"running": True}`.
3. The sync runs in a **subprocess** (`python -I warehouse_sync.py`) so a large copy cannot take the worker's memory with it. The job description, including the database password, is passed on standard input and is masked as `***` in any error text.
4. The copy is written to `<site>/private/nakhoda_warehouse/wh-<epoch>.duckdb.tmp`, then renamed with `os.replace`. Older `wh-*.duckdb*` files are deleted after the swap. DuckDB spills to `nakhoda_warehouse/spill`; the memory cap is 2 GB and 4 threads.
5. The database connection uses TLS mode `disabled` for a socket or loopback host, otherwise `required`, or `verify_ca` / `verify_identity` when `db_ssl_ca` is set (identity when `db_ssl_check_hostname` is set).

The result is `{tables, rows, seconds, size_mb, skipped}`. Building the registry loads DocType metadata without Redis and takes 90 to 200 seconds on a loaded machine; the copy itself takes about 20 seconds. Every sync is a **full rebuild**; there is no incremental sync.

The folder is deliberately outside `private/files`, so `bench backup --with-files` does not archive it. The copy is rebuildable.

## When the copy is used

`status()` returns `engine`, `active`, `reason`, `synced_at`, `age_hours`, `max_age_hours` and `building`. The copy is used only when it is **fresh**: age at most `warehouse_max_age_hours` **and** the code fingerprint matches.

| `reason` | Meaning | Fix |
|---|---|---|
| `null` | The DuckDB copy is active. | None. |
| `no_copy` | No copy exists, or the file cannot be opened. Requests use MariaDB. | Click **Rebuild**, or save with DuckDB selected, which starts a rebuild automatically. |
| `too_old` | Older than `warehouse_max_age_hours`. | The midnight job rebuilds it. Rebuild now, or raise the age limit. |
| `code_changed` | The fingerprint of `intelligence/**/*.py` and `api/intelligence/**/*.py` (relative path, mtime and size) differs from the one recorded at sync. | Rebuild. This follows every deploy that touches those directories. |

Falling back to MariaDB is automatic and silent to users; they only see slower dashboards. The choice is made once per request, and a file that cannot be opened pins that request to MariaDB. Cached payloads are keyed on `cache_token()` (`mysql` or `duckdb:<synced_at>`), so a new copy invalidates them.

## API

| Function | HTTP | Permission | Behaviour |
|---|---|---|---|
| `nakhoda.api.warehouse.status` | any | read | Returns the status above. |
| `nakhoda.api.warehouse.save(query_engine, max_age_hours)` | POST | write | Validates and saves. Starts a rebuild when DuckDB is chosen and there is no usable copy. |
| `nakhoda.api.warehouse.rebuild()` | POST | write | Enqueues a sync. |

Errors: `Query engine must be MariaDB or DuckDB.`, `Maximum copy age must be at least 1 hour.`, `Select DuckDB as the query engine before rebuilding.`

## Failures

| Message | Cause |
|---|---|
| `Warehouse sync copied no tables` | The subprocess ran but copied nothing; check database access and the subprocess's stderr tail in the error. |
| `Warehouse sync did not copy tabGL Entry; the dashboards cannot run without it` | The required table is missing or unreadable. |
| `Warehouse sync left out tables the dashboards read: ...` | Some registry tables were not copied. |
| `Warehouse sync failed: <tail of stderr>` | The subprocess exited with an error. |
| **Error Log** `Nakhoda warehouse: tables missing on this site` | Tables in the registry do not exist on this site (for example an app that is not installed). They are skipped, and listed in `skipped`. |

## Limits

- Any edit to the intelligence code invalidates the copy until the next sync (the `code_changed` reason).
- Rows deleted in MariaDB remain in the copy until the next full rebuild; up to one maximum age of stale rows is possible.
- The copy exists for the intelligence dashboards. Ask, verified queries and the pipeline grammar run through stock Insights against the site database, not DuckDB.
