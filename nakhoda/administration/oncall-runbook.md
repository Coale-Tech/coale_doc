---
title: On-call runbook
order: 90
---

This runbook is for the person paged when Nakhoda looks wrong. Nakhoda adds no telemetry of its own. Everything below is answered from five places Frappe already keeps: **Scheduled Job Log**, **Error Log**, **Nakhoda Agent Run**, **AI Usage Log** and, for Ask and reports, the Flow records (**Flow Run**, **Flow Trigger**).

Nothing Nakhoda schedules writes data that a re-run cannot recompute. When in doubt about a stuck job, clearing it and letting the next scheduler tick re-enqueue it is safe.

## First five minutes

1. Open **Error Log**, filter on title starting `Nakhoda`. Read the newest entries against the [title table](logs-and-error-codes.md#error-log-titles).
2. Open **Scheduled Job Log**, filter on the method names in [Scheduled jobs](scheduled-jobs.md); look for `Failed`, or for a job with no row for two days.
3. Run `bench --site <site> doctor` and confirm a worker is consuming `long` (see [Queues and workers](queues-and-workers.md)).
4. Check that the scheduler is enabled for the site.

## Questions and where to look

| Feature | Question | Where to look | Bad sign |
|---|---|---|---|
| Semantic profile (`semantic.profile.refresh`, `daily_long`) | Did last night's column profile finish? | **Scheduled Job Log**, method `nakhoda.semantic.profile.refresh`; `long` queue | Status `Failed`, or no row for 2 days. Answers then use an old profile and get worse, not wrong. |
| Same | Is it still running? | `bench --site <site> doctor`; the RQ `long` queue | Over 30 minutes on a large ledger is normal (13 minutes or more measured). Over 1 hour is not. |
| Dashboard warm pass (`refresh_dashboard_caches`, 06:00 and 13:00) | Did it run, and did an endpoint fail to resolve? | **Scheduled Job Log**; **Error Log** titled with the dashboard path | One Error Log per unresolved path means a renamed endpoint. A test (`test_warm_endpoints`) guards against this in the code. |
| Same | Is it queueing too much? | The RQ `long` queue length | A queue that never drains after 13:00. One pass enqueues at most 40 computes in total. |
| Quota reset (`reset_quota`, `reset_ai_quota`, daily) | Did quotas reset? | **Scheduled Job Log** | `Failed`; users report "quota reached" in the morning. See [AI quota and usage](ai-quota-and-usage.md). |
| Ask | Why did a question fail or answer slowly? | **Flow Run** for the question; **Nakhoda Agent Run** (status, error, duration) and **Thread Turn** on the older path; **Error Log** for the traceback | Runs ending in error. A duration beyond the model timeout means the model host is down or slow. |
| Executive report | Did a report generate or email? Did the trigger fire? | **Executive Report** row; **Flow Run** for the trigger; **Flow Trigger** `last_fired_at`; **Error Log**; **Email Queue** | See the table below. |
| DuckDB copy | Are dashboards slow? | `warehouse.status` (`reason`) | `no_copy`, `too_old` or `code_changed`. See [Warehouse and DuckDB](warehouse-and-duckdb.md). |

### Executive report: which sign means what

| What you see | Cause | Action |
|---|---|---|
| An **Executive Report** row, no **Email Queue** row | `executive_report_recipients` is empty in **Nakhoda Intelligence Settings** | Set recipients. Past reports are not re-sent. |
| No **Flow Trigger** rows titled `nakhoda/...` | No enabled **Flow Model** existed when the site last migrated | Add a Flow Model, then `bench --site <site> migrate`. |
| **Flow Run** failed | A Flow model or provider key problem | Fix the model or key in Flow; the next cron run retries. |
| `last_fired_at` is set but no report exists | The Flow daemon was down at fire time, so the run was skipped | Generate by hand with `executive.generate_executive_report`. Nothing falls back to a Frappe scheduler job. |

## Dashboards stay on "warming"

1. Is a worker consuming `long`? If not, start workers. The error shown to users says so, and also names `warm_all`.
2. Is the payload marked failed? After three failed attempts the recorded error is shown instead of retrying. Fix the cause (the error text, or the worker log for a killed worker), then clear the site cache with `bench --site <site> clear-cache`.

   > **Unverified:** that `clear-cache` removes the `nakhoda_ml_attempt` hash. The source stores it with `frappe.cache.hset` and shows no code that expires a record at three failures; confirm on a dev site.
3. Is the worker being killed for memory? The message "its worker process was killed" means so. Move the dashboards to the DuckDB copy or give the worker more memory.

## A stuck background job

`bench --site <site> doctor` lists queued and failed jobs. Clear the stuck RQ job (from the RQ dashboard or Redis tooling your bench uses). The next scheduler tick re-enqueues scheduled work. For the warehouse, delete a stale `<site>/locks/nakhoda_warehouse_sync.lock` only if no sync process is running.

## Differences from the shipped note

The repository's own `docs/oncall.md` says the warm pass shows up in the RQ `default` queue and enqueues "up to 40 cold computes per user". In the code the computes go to `long` and 40 is the total for the pass.
