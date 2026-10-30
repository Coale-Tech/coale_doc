---
title: Roles and Permissions
order: 50
---

Payroll Africa does not define its own roles; it relies on the standard Frappe HRMS role set. The table below shows which HRMS/Frappe roles are relevant and what each can do within the Payroll Africa context.

## Payroll Africa Settings

| Role | Read | Write |
|------|------|-------|
| System Manager | ✓ | ✓ |
| HR Manager | ✓ | ✓ |

Source: `payroll_africa_settings.json` permissions array (verified on site).

Only these two roles can enable/disable countries or change the master switch. Accounts users and HR Users cannot change settings.

## Country Settings DocTypes

Each country has its own single Settings DocType (e.g. `Kenya Payroll Settings`, `Zambia Payroll Settings`). All 54 of them ship with the same permissions:

| Role | Read | Write | Create |
|------|------|-------|--------|
| System Manager | ✓ | ✓ | ✓ |
| HR Manager | ✓ | ✓ | — |

Source: the `permissions` array of every `<country>_payroll_settings.json`. To let another role maintain rates, add a rule for it in **Role Permissions Manager**.

## Salary Slip (via HRMS)

The `calculate_deductions` and `recalculate_salary_slips` API endpoints check HRMS Salary Slip permissions before running:

- `calculate_deductions` — requires **read** permission on Salary Slip.
- `recalculate_salary_slips` / `recalculate_all_countries` — requires **write** permission on Salary Slip.

On this site the roles with write (and submit) permission on Salary Slip are **HR Manager** and **HR User**; **Employee** and **Employee Self Service** have read only.

## Rate review reminder recipient

The yearly rate-review email (see [Yearly Rate Review Reminder](../workflows/rate-review-reminder.md)) is sent to all users who have a role named exactly **Payroll Manager** (`tasks.py`). HRMS v16 does not ship that role and it does not exist on the sandbox site, so the reminder reaches nobody until you create a Role called `Payroll Manager` (**Role** list → **Add Role**) and assign it to the users who should receive it.

## Practical role assignments

| Person | Roles |
|--------|-------|
| Payroll administrator (maintains rates, runs payroll) | HR Manager, plus a custom `Payroll Manager` role to receive the yearly reminder |
| Payroll clerk (creates and submits slips) | HR User |
| Finance reviewer (reads slips, runs reports) | Accounts Manager or Accounts User |
| System admin (manages settings) | System Manager |

> **Unverified:** which roles can open each Payroll Africa report; check the report's **Roles** table before giving reports to Accounts users.
