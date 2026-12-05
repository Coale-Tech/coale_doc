---
title: Data Period
order: 540
---

A Data Period is a bounded date range, optionally tied to a fiscal year and a Period Type, that audit work and data analysis refer to. It is submittable: submitting the period makes it active, and after submission it can be closed or reopened with form buttons. Audit managers use it to fix which period of data is in scope and to prevent overlapping periods inside a fiscal year.

**Module:** Mkaguzi. **Kind:** submittable, tracks changes, import allowed.

![Data Period list view with a sample record](../images/data-period-01-list.png)

![Data Period form, Details tab with sample data](../images/data-period-02-form.png)

## Naming

Naming series (`naming_series` field).

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Period Name** | `period_name` | Data | v |  |  | Optional; defaults to the start month, for example `Jan 2026`. |
| **Start Date** | `start_date` | Date | v |  |  | Required. |
| **End Date** | `end_date` | Date | v |  |  | Required; must be after the start date. |
| **Fiscal Year** | `fiscal_year` | Link |  |  | -> `Fiscal Year` | Link to Fiscal Year; the overlap test only compares periods in the same fiscal year. |
| **Period Type** | `period_type` | Link |  |  | -> [Period Type](period-type.md) | Link to Period Type. |
| **Is Active** | `is_active` | Check |  | `0` |  | Default 0; set to 1 on submit. |
| **Is Closed** | `is_closed` | Check |  | `0` |  | Default 0; toggled by Close Period and Reopen Period. |
| **Description** | `description` | Text |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> [Data Period](data-period.md) | Read-only. Not copied. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v |  |  | v | v | v |
| Audit Manager | v | v | v |  |  |  |  | v | v | v |
| Auditor | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Fiscal Year` (stock Frappe/ERPNext DocType): via `fiscal_year`
- [Period Type](period-type.md): via `period_type`
- [Data Period](data-period.md): via `amended_from`

## Behaviour

- Validation: `End Date must be after Start Date` is thrown when End Date is not later than Start Date.
- Validation: `This period overlaps with existing period {0}` is thrown when another Data Period (not cancelled) in the same Fiscal Year has a date range that overlaps this one, with both end dates counted as inside the range.
- When Period Name is empty it is set to the start date formatted as `%b %Y`, for example `Jan 2026`.
- On submit, Is Active is set to 1.
- Form buttons (Actions group, shown only when the document is submitted): Close Period when Is Closed is off, and Reopen Period when it is on. They call `close_data_period` and `reopen_data_period`, which need write permission and set Is Closed, returning `Data Period closed successfully` or `Data Period reopened successfully`.
- In the form, entering Start Date while Period Name is empty fills Period Name with the `YYYY-MM` part of the date.
- Whitelisted `get_active_data_periods(fiscal_year=None)` returns submitted, active periods (name, period_name, start_date, end_date, fiscal_year, period_type, is_closed) ordered by start date. `get_current_data_period()` returns the submitted, active, not-closed period that contains today, or nothing.
- Whitelisted `create_fiscal_year(year, start_date, end_date)` needs create permission on Fiscal Year; it returns `Fiscal Year already exists` when the year exists and `Fiscal Year created successfully` otherwise.
- The DocType JSON sets the naming rule `naming_series:` but defines no Naming Series field. > **Unverified:** confirm on your site how new Data Period records are named.
- Quick entry and data import are enabled; track changes is on. Permissions: System Manager can read, write, create, delete and submit; Audit Manager can read, write and create; Auditor can read. No Workflow is attached.

## Related pages

- [Reference index](README.md)
