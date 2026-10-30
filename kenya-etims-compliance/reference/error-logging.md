---
title: Error Logging
order: 20
---

# Error Logging

Error Logging is the app's own log DocType. It is separate from the standard Frappe **Error Log**. Use it to review permission-check entries and the older eTIMS errors that are still stored on the site.

![Error Logging list on the local site](../images/error-logging-01-list.png)

## At a glance

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Naming | `format:ETIMS-ERR-{####}` (expression, old style) |
| Allow rename | Yes |
| Track changes | Yes |
| Default sort | `creation` descending |
| Submittable | No |
| Controller | `ErrorLogging(Document)`, empty (`pass`) |
| Form script | `error_logging.js`, entirely commented out |
| Desk URL | `/app/error-logging` |

## Fields

| Label | Fieldname | Type | Required | In list view | Notes |
|---|---|---|---|---|---|
| Title | `title` | Data | Yes | Yes | Short label, for example `Permission Check: <action> on <doctype>`. |
| Description | `description` | Code | No | Yes | Free text: user, action, DocType, result and timestamp. |

## Permissions

| Role | Create | Read | Write | Delete | Report | Export | Print | Email |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Manager | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes |
| eTIMS Auditor | No | Yes | No | No | Yes | Yes | Yes | No |
| Sales User | No | Yes | No | No | Yes | Yes | Yes | Yes |

The eTIMS role rows are also applied by `installation/etims_roles.py`.

## What writes to it

- The only code in the current app that creates records is `utils/permissions.py` (`log_permission_check`). It inserts a record titled `Permission Check: <action> on <doctype>`. It runs only when **Enable Error Logging** is on in [eTIMS Settings](etims-settings.md). Its caller is the eTIMS Stock Release Number controller.
- KRA call failures from the sync, queue and scheduler code go to the standard Frappe **Error Log** (`frappe.log_error`), not to this DocType. See [Error logging](../administration/error-logging.md).
- The site has 14 records titled **Item Registration** and **TIS Device Verification**, shown in the screenshot. Some use hash names, such as `8p22mmua5j`, and others use `ETIMS-ERR-0053`/`-0054`. No code in the current app creates records with these titles, so they come from an earlier version of the app.

> **Unverified:** which earlier code wrote the *Item Registration* and *TIS Device Verification* records.

## Where it is used

- Number card **Errors This Month** (`setup_dashboard.py`): counts Error Logging records, with no filter.
- Dashboard chart **eTIMS Errors Trend**: counts by `creation`.
- `custom_methods/dashboard.py`: `errors_this_month` counts Error Logging records created since the start of the month.
- Workspace and sidebar link **Error Logging** (labelled **Error Log** in `fixtures/workspace_sidebar.json`).

> **Known issue:** the error card and the chart count only this DocType. Failed KRA calls logged to Frappe **Error Log** and failed eTIMS Invoice Queue entries are not counted.

## Related pages

- [Error logging (administration)](../administration/error-logging.md)
- [Error codes](../administration/error-codes.md)
- [Troubleshooting](../administration/troubleshooting.md)
