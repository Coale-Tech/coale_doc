---
title: Queues and workers
order: 20
---

Nakhoda never does slow work inside a web request. Dashboard computation, the DuckDB copy and the semantic scan are all background jobs on the `long` queue, so a site with no worker listening on `long` shows dashboards as permanently "warming".

## Jobs by queue

| Job | Queue | Timeout (s) | De-duplication | Started by |
|---|---|---|---|---|
| `nakhoda.intelligence.utils.compute_dashboard` | `long` | 1200 | `deduplicate=True`, job id `nakhoda_ml_dashboard:<digest>` | A dashboard request with no cached payload; `refresh_dashboard_caches` |
| `nakhoda.intelligence.warehouse.sync` | `long` | 1500 (`SYNC_TIMEOUT` 1200 + 300) | `deduplicate`, job id `nakhoda_warehouse_sync`; also a file lock | `warehouse.refresh` (cron), **Rebuild** in the query-engine settings |
| `nakhoda.semantic.profile.run_after_migrate` | `long` | 1800 | none | `bench migrate` |
| `nakhoda.api.semantic.run_regenerate` | `long` | queue default | job id `nakhoda-semantic-sync`; a second request while one is queued returns `{"queued": False, "reason": "in_progress"}` | `semantic.regenerate` (admin only) |
| `nakhoda.semantic.profile.refresh` | `long` (via `daily_long`) | queue default | scheduler | Daily |

`default`-queue jobs are killed at 300 seconds. That is why nothing above that can run long is on `default`.

## Worker requirements

- At least one worker must consume `long`. The app does not configure workers; use your bench's standard worker setup.
- If dashboards cannot compute because no worker is consuming the queue, the app records this error for the dashboard (quoted exactly):

  `No background worker is consuming the long queue, so dashboards cannot be computed. Start the workers, or run `bench --site SITE execute nakhoda.intelligence.utils.warm_all`.`

- If a worker is killed mid-job (out of memory, restart), the job leaves no error. After a bounded wait Nakhoda reports:

  `The background compute for this dashboard stopped without reporting an error -- its worker process was killed. Check the bench's worker logs.`

## The warehouse lock

`warehouse.sync` takes a file lock at `<site>/locks/nakhoda_warehouse_sync.lock` with `timeout=0`. A second sync started while one is running does not wait: it returns `{"running": True}`. If a worker dies and leaves the lock, remove the stale lock file after confirming no sync process is alive.

## Template import lock

Importing or updating an intelligence template takes a `filelock` named `nakhoda_intelligence_template_import_<template name with / replaced by _>` (timeout 60 seconds), because there is one shared copy per site. Two administrators importing the same template at once serialise instead of creating duplicates.

## Running work by hand

| Task | Command |
|---|---|
| Warm every dashboard now, without a worker | `bench --site <site> execute nakhoda.intelligence.utils.warm_all` |
| Refresh the semantic profile | `bench --site <site> execute nakhoda.semantic.profile.refresh` |
| Rebuild the DuckDB copy | `bench --site <site> execute nakhoda.intelligence.warehouse.sync` |

`warm_all(users=None)` falls back to a list of 12 endpoints when no demand has been recorded. Off-request callers (jobs, the scheduler, `bench execute`) compute inline instead of enqueueing.

> **Unverified:** the `bench execute` commands for `profile.refresh` and `warehouse.sync` are inferred from the function names (both take no required arguments in the source). Only `warm_all` is quoted from the app's own error text.
