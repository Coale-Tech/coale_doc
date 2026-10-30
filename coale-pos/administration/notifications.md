---
title: Notifications
order: 20
---

Coale POS emits two classes of notification: **emails** sent by scheduler tasks and **Frappe Notification Logs** (the bell-icon alerts visible on the Desk header). The app does not register any `Notification` DocType fixtures that fire on document save; all alerts are generated programmatically.

## Emails

### Daily POS Summary

**When:** Once per day, triggered by `coale_pos.tasks.generate_daily_summary_notification` (part of the `daily` scheduler entry — see [Scheduled Jobs](scheduled-jobs.md)).

**Recipients:** Every Frappe user who holds the **POS Manager** role (`frappe.get_all("Has Role", filters={"role": "POS Manager"}, fields=["parent as user"])`).

**Subject:** `POS Daily Summary - YYYY-MM-DD` (where the date is yesterday).

**Body (HTML):** Four bullet points:
- Total Invoices (count of submitted POS invoices for the day)
- Total Sales (formatted currency)
- Total Returns (formatted currency)
- Unique Customers (distinct customer count)

**Sent via:** `frappe.sendmail(now=True)` — synchronous send from the scheduler worker.

**No email if:** yesterday had zero POS invoices. The check `if summary and summary[0].total_invoices > 0` guards against sending empty emails.

**How to disable:** Remove the `generate_daily_summary_notification` call from `coale_pos/tasks.py → daily()`, or change `scheduler_events.daily` in `hooks.py`. Do not edit the shipped source without forking; add an override in a custom app instead.

### Weekly Performance Report

**When:** Once per week, triggered by `coale_pos.tasks.generate_weekly_performance_report`.

**Recipients:** POS Manager users (same query as daily summary).

**Subject:** Week-over-week comparison of POS totals (exact subject is generated in `generate_weekly_performance_report`).

**Source:** `coale_pos/tasks.py` lines 350–385.

## Frappe Notification Logs (Desk bell)

These appear as `Notification Log` documents (type: `Alert`) and show in the Desk notification panel for the targeted user.

### Stale Session Alert

**When:** Triggered by `coale_pos.tasks.check_stale_sessions` (daily scheduler), for any POS Opening Entry open more than 24 hours without a paired closing entry.

**Recipient:** The `user` field of the stale POS Opening Entry — the cashier who opened the session.

**Subject:** `POS Session Not Closed - <pos_profile>`

**Body:** `Your POS session for <profile> opened on <date> has been open for more than 24 hours. Please close the session or contact your manager.`

**Document link:** `POS Opening Entry / <name>` — clicking the notification navigates to the opening entry.

**Source:** `coale_pos/tasks.py` lines 178–193.

### Low Stock Alert

**When:** Triggered by `coale_pos.tasks.check_low_stock_alerts` (hourly scheduler), for every `Stock Alert` record whose item's bin quantity falls below `reorder_level`.

**Recipient:** The `notify_user` field on the `Stock Alert` document.

**Document link:** `Stock Alert / <name>`.

**Source:** `coale_pos/tasks.py` lines 267–329.

> **Note:** The exact notification log fields for the low stock alert depend on the `Stock Alert` DocType configuration. See [stock-alert.md](../reference/stock-alert.md) for the full field list.

## Realtime events (Socket.IO)

The frontend uses Socket.IO to receive push updates from the server. The following realtime events are emitted by the backend:

| Event | When emitted | Source |
|---|---|---|
| `pos_sync_complete` | After a successful offline sync batch | `coale_pos/api/offline_sync.py` |
| `pos_approval_update` | When a manager approves or rejects a return or discount request | `coale_pos/api/approvals.py` |
| `pos_session_update` | When a session's status changes (opened, closed) | `coale_pos/api/session_management.py` |

Socket.IO connection details (site name used as namespace, port for dev benches) are returned by the `coale_pos.api.settings.get_site_info` whitelist method, which is called by the Vue app on startup.

## Frappe Notification fixtures

The app exports a `Notification` fixture filter (`{"dt": "Notification", "filters": [["module", "=", "Coale POS"]]}`) in `hooks.py`. As of the current version, **no Notification documents are shipped** in this filter — the notification fixtures list is intentionally empty. All alerts are code-generated (see above).

> **Unverified:** The exact content of weekly report emails and whether any Notification DocType records exist on a live site were not confirmed by running the app in a test environment. The code paths above are derived from `coale_pos/tasks.py`.
