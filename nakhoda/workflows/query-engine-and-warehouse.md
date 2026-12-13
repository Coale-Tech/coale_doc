---
title: Query engine and warehouse
order: 120
---

Every Ask answer, verified query and template dashboard runs through one engine: a short pipeline of named operations that Nakhoda compiles to a single SQL statement. Because the model never writes SQL, a question cannot read a table or column you may not read, and every answer can be inspected step by step. This page explains the operations, the limits you can change, and the optional DuckDB copy.

## The operation grammar

The grammar is closed. A pipeline is an ordered list of operations, starting with `source`.

| Operation | Does |
|---|---|
| `source` | Picks the table that defines the grain |
| `join` | Brings named columns from another table into scope, with explicit new names |
| `filter` | Drops rows |
| `select` | Chooses and renames the columns in scope |
| `summarize` | Changes the grain: group keys plus aggregate measures |
| `order_by` | Sorts |
| `limit` | Truncates |
| `forecast` | Projects a value column forward in time |
| `detect_anomalies` | Flags outlying rows in a value column |
| `segment` | Clusters rows (RFM plus k-means) |
| `score` | Trains on labelled rows, then scores every row |

Rules that follow from the design:

- **Scope is explicit.** After `summarize`, only the group keys and measures remain; a later step cannot reach back to raw columns. An unresolvable column fails at its step.
- **Machine-learning operations come last.** `forecast`, `detect_anomalies`, `segment` and `score` cannot be compiled to SQL, so at most one may appear, and only in the final position. A pipeline is "SQL, then optionally one ML step".
- **There is no `sql`, `code` or `custom_operation`.** Pipelines that try are refused with the title "Invalid pipeline".
- **Permissions are applied before the ML step.** The frame the ML step receives is already filtered to your rows and capped, so an ML result inherits the filtering.

The ML operations use scikit-learn and statsmodels with fresh fits on every call. Nothing is persisted between requests.

> **Mismatch:** The docstring of `nakhoda/api/__init__.py` still says "seven operations". The engine in `engine/operations.py` admits eleven.

## Limits and switches

Set these in **Settings**, **General** tab (the "Query engine" section is embedded there) or on `Nakhoda Settings` (`/app/nakhoda-settings`).

| Setting | Field | Why it exists |
|---|---|---|
| **Max Rows Returned** | `max_rows` | Caps any pipeline result. Default `DEFAULT_MAX_ROWS` = 100,000. Stops one question from pulling the whole ledger |
| **Result Cache TTL (Seconds)** | `cache_ttl` | How long a result is reused |
| **Fail On Unreadable Columns** | `strict_columns` | Off (default): a column you may not read is silently dropped from the result. On: the pipeline raises. The column is never returned in either case |

Ask itself caps what it shows at 100 rows and sends the model 50.

## MariaDB or DuckDB

By default questions run against your live site database (the source named "Site DB"). Large ledgers can make analytical questions slow there, so Nakhoda can keep a read-only DuckDB copy and query that instead.

1. Open **Settings** and the **General** tab, **Query engine** section.
2. Choose **MariaDB** or **DuckDB**.
3. For DuckDB set the maximum copy age in hours (the default shown is 26).
4. Click **Rebuild now** to build the copy immediately (DuckDB only), then **Apply** to save.

Behaviour:

- The copy is rebuilt every night by the scheduler (`0 0 * * *`, `nakhoda.intelligence.warehouse.refresh`), which only enqueues a rebuild job on the `long` queue.
- If the copy cannot be used, Nakhoda falls back to MariaDB and reports why:

| Reason | Message |
|---|---|
| `no_copy` | "No copy has been built yet." |
| `too_old` | "The copy is older than the maximum age." |
| `code_changed` | "The dashboards changed since the copy was built." |

- The settings are stored on `Nakhoda Settings` as `query_engine` and `warehouse_max_age_hours`. The endpoints are `nakhoda.api.warehouse.status` (read), `save` (POST, write) and `rebuild` (POST, write).

| Error | Cause |
|---|---|
| Query engine must be MariaDB or DuckDB. | `save` received another value |
| Maximum copy age must be at least 1 hour. | `max_age_hours` is below 1 |
| Select DuckDB as the query engine before rebuilding. | **Rebuild now** was used while MariaDB is selected |

## Dashboard caching, for context

The server-side intelligence dashboards use a separate cache: a payload is cached for 24 hours per user and permission set, recomputed in the background, and warmed twice a day. See [Shared controls](../reports/shared-controls.md).

## Verify

- Ask for a list that should exceed your cap, with a small `max_rows`. The metric line shows "truncated".
- Switch to DuckDB, click **Rebuild now**, and ask a large aggregate. Compare elapsed milliseconds with MariaDB.
