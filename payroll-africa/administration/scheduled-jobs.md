---
title: Scheduled Jobs
order: 10
---

Payroll Africa registers one Scheduled Job Type with the Frappe scheduler: an annual notification that prompts Payroll Managers to review statutory rates at the start of each calendar year.

## The notify_rate_review job

**Method:** `payroll_africa.tasks.notify_rate_review`
**Frequency:** Yearly (next run: 01-01-2027 00:00:00 Africa/Nairobi in the sample site)

![Scheduled Job Type form for payroll_africa.tasks.notify_rate_review](../images/administration-scheduled-jobs-01-form.png)

The job is declared in `hooks.py`:

```python
scheduler_events = {
    "yearly": [
        "payroll_africa.tasks.notify_rate_review",
    ],
}
```

### What it does

1. Calls `payroll_africa.boot.get_enabled_countries()` to obtain the list of currently-enabled countries.
2. If no countries are enabled, exits immediately without sending mail.
3. Queries `Has Role` for all users whose role is **Payroll Manager**.
4. If no Payroll Managers exist, exits without sending mail.
5. Sends each Payroll Manager one email with:
   - **Subject:** `Action Required: Review Payroll Africa Statutory Rates`
   - **Body:** `A new year has started. Please review and update statutory rates for: <comma-separated list of enabled countries>.`
   - `delayed=False` — the email is sent immediately (not queued for the email queue).

### When it fires

Frappe's `yearly` scheduler event fires when a job with that frequency has not run since the start of the current calendar year, and the scheduler processes events. On the sample site the **Stopped** checkbox is unchecked, meaning the scheduler will run it on 1 January 2027.

### Monitoring

Go to **System → Background Job → Scheduled Job Type** and open the `payroll_africa.tasks.notify_rate_review` record to see:

| Field | Value |
|---|---|
| Method | `payroll_africa.tasks.notify_rate_review` |
| Frequency | Yearly |
| Next Execution | 01-01-2027 00:00:00 |
| Stopped | unchecked (enabled) |

**Scheduled Job Log** (linked from the form via the **Scheduled Job Log** tab) shows each historical run with its status and any error message.

### Manually triggering

To send the annual notification outside of the scheduler (for example, after a rates update mid-year):

```python
# bench --site <site> console
import frappe
frappe.set_user("Administrator")
from payroll_africa.tasks import notify_rate_review
notify_rate_review()
frappe.db.commit()
```

No return value; output appears in logs and the Payroll Manager inboxes.

### No other scheduled jobs

Payroll Africa does not register any daily, weekly, monthly, or hourly jobs. Payroll Entry creation and Salary Slip generation are initiated manually by HR staff (or via Payroll Entry's batch processing), not by background tasks.
