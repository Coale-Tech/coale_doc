---
title: Scheduled jobs
order: 10
---

Nakhoda registers a small number of Frappe scheduler jobs, three migrate hooks and a set of Flow triggers. This page lists each one, what it does and what happens when it fails. Nothing here is recomputable only once: every job either rebuilds a cache or sends a report that can be generated again.

All entries come from `nakhoda/hooks.py`.

## Scheduler events

| Event | Function | What it does | Why it exists |
|---|---|---|---|
| `daily` | `nakhoda.agent.quota.reset_quota` | Calls `reset_if_due` on **Nakhoda Settings** and commits. | A backstop. The quota window is also evaluated lazily whenever the quota is read, so a site with no scheduler still resets on the next question. |
| `daily` | `nakhoda.intelligence.analytics.ml_engine.reset_ai_quota` | Sets `Nakhoda Intelligence Settings.ai_quota_used` to `0` and commits. | The intelligence AI quota is a plain counter with no window logic, so something has to zero it. See [AI quota and usage](ai-quota-and-usage.md). |
| `daily_long` | `nakhoda.semantic.profile.refresh` | Rescans the site's tables for columns that hold no data and stores the result. | The scan takes minutes on a large ledger (13 minutes or more measured on a big site, about a minute on a small one). A `daily` job runs on the `default` queue, which kills a job at 300 seconds, so the scan runs on `daily_long`. |
| `cron` `0 6,13 * * *` | `nakhoda.intelligence.utils.refresh_dashboard_caches` | Re-warms the dashboard payload cache for recently requested dashboards. | Dashboards are never computed inside a web request; this keeps what users asked for fresh. See [Caching](caching.md). |
| `cron` `0 0 * * *` | `nakhoda.intelligence.warehouse.refresh` | Enqueues `warehouse.sync` on `long`, **only** when `query_engine` is `DuckDB`. | Keeps the DuckDB copy inside its maximum age. See [Warehouse and DuckDB](warehouse-and-duckdb.md). |

Cron times are the server's time zone.

> The docstrings in `intelligence/utils.py` call `refresh_dashboard_caches` "hourly". `hooks.py` is what runs: twice a day, at 06:00 and 13:00.

`refresh_dashboard_caches` warms at most 40 dashboard payloads per pass, newest demand first. `docs/oncall.md` says "up to 40 cold computes per user"; in the code the limit (`_WARM_BATCH = 40`) applies to the whole pass, not per user.

### Not scheduled

The ML trainers in `intelligence/scheduler.py` are not in `scheduler_events`. They run in the foreground when someone calls `model_ops.retrain` or `general.run_all_models`. If you expect models to retrain on their own, they do not.

## Migrate and install hooks

| Hook | Function | Behaviour |
|---|---|---|
| `before_install` | `nakhoda.install.check_frappe_version` | Throws `Nakhoda needs Frappe 16.60 or newer (Frappe Flow); found {0}.` below 16.60. |
| `before_install` | `nakhoda.install.check_insights_version` | Throws `Nakhoda needs Frappe Insights 3.50 or newer 3.x; it is not installed.` or `Nakhoda supports Frappe Insights >=3.50,<4; found {0}.` |
| `after_install` | `nakhoda.install.after_install` | Runs `copy_settings()` from the `copy_insights_settings` patch, because `bench install-app` marks patches as done without running them. |
| `before_migrate` | `nakhoda.install.mark_legacy_v2_check_done` | If Insights is installed but the `Insights Query` table does not exist, records stock Insights' `check_legacy_v2_data_before_upgrade` patch as run in **Patch Log**. Without it, migrate fails with a MariaDB 1146 "table doesn't exist" error on a site that came from the previous Coale Insights fork. |
| `after_migrate` | `nakhoda.api.templates.sync_intelligence_template_updates` | Commits, then walks every imported intelligence template copy. See below. |
| `after_migrate` | `nakhoda.semantic.profile.enqueue_after_migrate` | Enqueues `run_after_migrate` on `long` with `timeout=1800`. It runs `refresh()` then `curation.sync()`, never raises, and on failure writes an **Error Log** titled `Nakhoda semantic profile refresh/curation failed`. |

### Template sync after migrate

For each imported **Nakhoda Intelligence Template** copy:

| Copy's state | Action |
|---|---|
| No `imported_version` | Adopts the shipped version number with **no** checksum. The copy is therefore counted as customised and is never overwritten. |
| Older version and not customised | Updated in place from the shipped template. |
| Older version and customised | Left alone. |

Each copy is committed on its own. A failure rolls that copy back and writes an **Error Log** entry `Failed to sync intelligence template {name}`; the remaining copies still run. A copy is "customised" when its stored checksum is missing or differs from the checksum of its current fields. See [Intelligence templates](../developer/intelligence-templates.md).

## Executive report triggers

The daily, weekly and monthly executive reports are **Flow Triggers**, not Frappe scheduler events. They are declared by `nakhoda.ai.executive.triggers` (the `flow_triggers` hook) and created on `bench migrate`.

| Trigger name | Cron (server time) |
|---|---|
| `nakhoda/Daily executive report` | `0 7 * * *` |
| `nakhoda/Weekly executive report` | `0 7 * * 1` |
| `nakhoda/Monthly executive report` | `0 7 1 * *` |

Each trigger runs the Flow agent `Executive Reporter` as `Administrator`, because the report covers the whole company. The agent has one tool, `send_executive_report(report_type)`, and `max_iterations` of 4.

Behaviour to know:

- **A model is required.** `agents()` returns an empty list when no enabled **Flow Model** exists (the first enabled model is the default). The triggers stay declared and begin working at the first `bench migrate` after a model is added. If the trigger rows are missing, add a model and migrate.
- **Recipients.** The report is always stored as an **Executive Report** row. It is emailed only if `executive_report_recipients` in **Nakhoda Intelligence Settings** is set. With none set the result is `Report stored; no recipients set, nothing sent`.
- **No fallback.** If the Flow daemon is down when a cron fires, the trigger's `last_fired_at` is already set and that report is skipped. Nothing re-runs it from the Frappe scheduler. Generate the missed report by hand with `executive.generate_executive_report`.
- **A failed run** means a Flow model or provider-key problem; check the **Flow Run** row.

> **Unverified:** `send_executive_report` is declared with `requires_confirmation=True` and `background=True`. This page does not establish how Flow treats a confirmation request on a trigger-started run.

## Checking that jobs ran

Open **Scheduled Job Log** and filter on the method names above. For triggers, open **Flow Trigger** (rows titled `nakhoda/...`) and **Flow Run**. The [on-call runbook](oncall-runbook.md) has the full list of telemetry.
