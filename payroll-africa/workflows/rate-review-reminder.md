---
title: Yearly Rate Review Reminder
order: 80
---

Statutory contribution rates across 54 countries change frequently, usually at the start of a calendar year. Payroll Africa sends an automated email once a year to remind users with the **Payroll Manager** role to review and update rates before the first payroll run of the year.

## How it works

The scheduled job `payroll_africa.tasks.notify_rate_review` runs on the `yearly` scheduler event (first run of each calendar year). It:

1. Calls `get_enabled_countries()` to build the list of currently-enabled countries.
2. Finds all users with the **Payroll Manager** role (`Has Role` table, `parenttype = "User"`).
3. Sends each Payroll Manager a plain-text email:

   - **Subject:** *Action Required: Review Payroll Africa Statutory Rates*
   - **Body:** *A new year has started. Please review and update statutory rates for: Kenya, Zambia, South Africa, …*

If no countries are enabled, or no user has the Payroll Manager role, the job returns without sending anything and without logging.

## Prerequisites

- A Role named exactly **Payroll Manager** must exist and be assigned to at least one user. HRMS v16 does not create this role, and it does not exist on the sandbox site, so out of the box the reminder is never sent.
- The scheduler must be enabled for the site and the background workers must be running.
- The site's outbound email must be configured. Verify via **Settings → Email Account**.

## Creating and assigning the Payroll Manager role

1. Open the **Role** list (`/desk/role`) and click **Add Role**.
2. Set **Role Name** to `Payroll Manager` (exact spelling) and save.
3. Open each user who should receive the reminder (`/desk/user`), add **Payroll Manager** in the **Roles** section, and save.

On the sandbox the job is registered as a **Scheduled Job Type** for `payroll_africa.tasks.notify_rate_review` with frequency **Yearly**.

## When the reminder fires

The `yearly` scheduler event runs once per calendar year. On the Frappe scheduler, this triggers on the first scheduler tick of the new year (exact timing depends on the scheduler polling interval and server timezone).

## Manually reviewing rates

The automated reminder is advisory. To check whether all enabled countries have up-to-date rates:

1. Run the **Rate Change Audit Trail** report (`/desk/query-report/Rate Change Audit Trail`). It lists field changes recorded in the Version log of the country Settings DocTypes, with columns Country, Settings DocType, Field, Old Value, New Value, Changed By and Changed On. Filters: **Country** (the select offers Kenya, Uganda, Tanzania, Rwanda, Burundi, Malawi, Zambia, Mozambique, Angola, Nigeria and DRC), **From Date** (default three months ago) and **To Date** (default today). See [Rate Change Audit Trail](../reports/rate-change-audit-trail.md).
2. Open each enabled country's Settings and check **Effective From**.
3. Compare against known gazette dates for each country.
4. For each country with an outdated `effective_from`, follow [Changing Statutory Rates](changing-statutory-rates.md).
5. If slips for the new period were already created as drafts with the old rates, run [Recalculating Draft Salary Slips](recalculating-salary-slips.md).

## Scheduler configuration

The yearly job is declared in `hooks.py`:

```python
scheduler_events = {
    "yearly": [
        "payroll_africa.tasks.notify_rate_review",
    ],
}
```

No other scheduled jobs are registered by Payroll Africa.
