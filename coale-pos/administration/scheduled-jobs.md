---
title: Scheduled Jobs
order: 10
---

Coale POS registers three scheduler bands — daily, hourly, and weekly — through `scheduler_events` in `coale_pos/hooks.py`. Each band calls a single entry-point function in `coale_pos/tasks.py` that fans out to the individual task functions listed below.

![Scheduled Job Type list for Coale POS](../images/administration-scheduled-jobs-01-list.png)
*Desk → Scheduled Job Type, showing the three Coale POS entries.*

## Hooks declaration

Source: `coale_pos/coale_pos/hooks.py` lines 109–119.

```python
scheduler_events = {
    "daily": [
        "coale_pos.tasks.daily"
    ],
    "hourly": [
        "coale_pos.tasks.hourly"
    ],
    "weekly": [
        "coale_pos.tasks.weekly"
    ]
}
```

Each string is a dotted Python path. Frappe resolves them via `frappe.utils.scheduler.run_scheduled_job`.

## Daily tasks (`coale_pos.tasks.daily`)

Runs once per day, typically between midnight and 1 AM in the site's timezone, driven by the Frappe `daily` cron slot.

| Sub-task | Function | What it does |
|---|---|---|
| Clean sync logs | `cleanup_old_sync_logs(days_old=30)` | Deletes `tabOffline Sync Log` rows older than 30 days **where status = 'Synced'**. Failed and Pending rows are kept for investigation. Issues a raw `DELETE` + `frappe.db.commit()`. |
| Daily summary notification | `generate_daily_summary_notification()` | Queries `tabSales Invoice` for yesterday's POS submissions (count, total sales, total returns, unique customers). Sends an email via `frappe.sendmail` to every user who holds the **POS Manager** role. Subject: `POS Daily Summary - YYYY-MM-DD`. |
| Stale session check | `check_stale_sessions(hours_threshold=24)` | Finds `POS Opening Entry` rows with `status = 'Open'` and `creation < now - 24h` that have no matching submitted `POS Closing Entry`. Inserts a **Notification Log** (`type: Alert`) for the session owner. Also calls `frappe.log_error` with title `POS Stale Session Alert` if any stale sessions are found. |
| Activity log cleanup | `cleanup_old_activity_logs(days_old=90)` | Deletes `tabActivity Log` rows older than 90 days whose `reference_doctype` is `Sales Invoice`, `POS Opening Entry`, or `POS Closing Entry`. |

### Daily task error handling

Each sub-task is wrapped in its own `try/except`. A failure in one sub-task does not stop the others. Errors are recorded in `tabError Log` with title `POS Task Error` via `frappe.log_error`.

## Hourly tasks (`coale_pos.tasks.hourly`)

Runs every clock hour.

| Sub-task | Function | What it does |
|---|---|---|
| Pending offline sync | `sync_pending_offline_data()` | Queries `tabOffline Sync Log` for rows with `status IN ('Pending', 'Failed')` and `sync_attempts < 3`. For each, re-calls `coale_pos.api.pos.create_pos_invoice` and updates the log row status to `Synced` or increments `sync_attempts` on failure. |
| Low stock alerts | `check_low_stock_alerts()` | Queries `tabStock Alert` records for the configured warehouse. If current bin qty falls below `reorder_level`, inserts a **Notification Log** for the configured recipient. Also logs to `tabError Log` as `POS Low Stock Alert` if any alerts fire. |
| Expired coupon cleanup | `cleanup_expired_coupons()` | Marks Coupon Code records as **Expired** where `valid_upto < today` and status is still **Active** (uses `frappe.db.set_value`). |
| Stale IoT device check | `check_stale_iot_devices(hours_threshold=4)` | Sets `status = 'Inactive'` on any `IoT Device` whose `last_seen` is more than 4 hours ago. Logs errors as `POS Task Error`. |

## Weekly tasks (`coale_pos.tasks.weekly`)

Runs once per week on the day set in the Frappe scheduler configuration (default Sunday).

| Sub-task | Function | What it does |
|---|---|---|
| Weekly performance report | `generate_weekly_performance_report()` | Builds a week-over-week comparison of POS invoice totals and sends an HTML email to POS Manager users. |
| Error log cleanup | `cleanup_old_error_logs(days_old=30)` | Deletes `tabError Log` rows older than 30 days whose `method` contains the string `POS Task Error`. |

## Viewing and manually triggering jobs

To see all scheduled jobs registered by Coale POS:

1. Go to **Desk → Scheduled Job Type**.
2. Filter the **Method** column to `coale_pos`.

To run a job immediately for testing:

```bash
cd /Users/mac/ERPNext/<bench> && \
echo "from coale_pos.tasks import daily; daily(); frappe.db.commit()" | \
bench --site <site> console
```

Replace `daily` with `hourly` or `weekly` as needed.

## Scheduler prerequisites

The Frappe scheduler must be running. Check with:

```bash
bench scheduler status
```

If it shows `inactive`, start it with `bench start` (development) or ensure the production `supervisor` `frappe-schedule` process is running.

## Error monitoring

All scheduler errors land in **Desk → Error Log**. Filter `Method` = `POS Task Error` to isolate Coale POS scheduler failures from other framework errors.

![Error Log list filtered on Method containing POS](../images/administration-troubleshooting-01-error-log.png)
*Error Log list filtered on Method containing `POS`. Scheduler failures appear here as `POS Task Error` entries.*
