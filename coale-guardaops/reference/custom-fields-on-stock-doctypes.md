---
title: Custom fields on stock DocTypes
order: 250
---

Coale GuardaOps adds four Custom Fields to stock DocTypes (three on **Employee**, one on **Attendance**), ships six roles, and hooks into **Employee** saves, **Attendance** creation, **Item**, **Material Request** and **Sales Invoice**. Everything here is declared in the app's `fixtures/custom_field.json`, `hooks.py`, `install.py` and the code that writes to these DocTypes; nothing is added to any other stock DocType.

## Custom fields

The fixture file lists exactly four Custom Fields, and `hooks.py` exports exactly these four (`fixtures = [{"dt": "Custom Field", "filters": [["name", "in", [...]]]}]`), so they are installed with the app and re-exported with `bench export-fixtures`.

| DocType | Label | Fieldname | Type | Position | Default | What it is for |
|---|---|---|---|---|---|---|
| Employee | **GuardForce Details** | `guardforce_details_section` | Section Break | after `company_email` | - | Groups the two guard fields below on the Employee form. |
| Employee | **GW Number** | `gw_number` | Data | after the section break | - | The guard's badge number. Not translatable. See Usage. |
| Employee | **Guard Rank** | `guard_rank` | Data | after `gw_number` | - | The guard's rank, free text (the sandbox record shows `Supervisor`). Not translatable. |
| Attendance | **Face Verified** | `face_verified` | Check | after `shift` | `0` | Whether the guard's face was verified at check-in. Filled when the app creates the Attendance at check-out. |

![GuardForce Details section on an Employee](../images/custom-fields-on-stock-doctypes-01-employee-section.png)

The section appears on the Employee form after the company e-mail fields; the **Unsubscribed** check box shown under it belongs to the stock form, not to this app.

![Face Verified on an Attendance created by a Guard Deployment](../images/custom-fields-on-stock-doctypes-02-attendance-form.png)

The **Employee Checkin** connection at the top of the Attendance form is HRMS's, not this app's.

### Usage

| Field | Read or written by |
|---|---|
| `Employee.gw_number` | Shown in [Guard Team Member](guard-team-member.md) and [Standby Guard](standby-guard.md) (fetched into `gw_number`); copied to **Reporter Badge Number** on an [Occurrence](occurrence.md) raised from the mobile API or SOS; returned by `get_my_profile` and the team dashboard; used in the **Forward Deployment Plan** report and the guard list of `api.reports`. |
| `Employee.guard_rank` | Fetched into [Standby Guard](standby-guard.md) (`guard_rank`); copied to **Reporter Rank** on an Occurrence; returned by `get_my_profile`. |
| `Attendance.face_verified` | Written by `GuardDeployment.sync_attendance` (see below). Nothing in the app reads it back. |

Both Employee fields are read in code with `getattr(emp, "gw_number", None)`, so the code keeps working, with empty values, on a site where the fixture was not imported. The Attendance field is set only `if hasattr(att, "face_verified")`.

## Roles

`install.after_install` (`create_roles`) creates these roles if they do not exist, and `hooks.py` exports every Role whose name starts with `GuardForce` as a fixture:

`GuardForce Guard`, `GuardForce Site Supervisor`, `GuardForce Ops Manager`, `GuardForce Country Manager`, `GuardForce Regional Director`, `GuardForce Admin`.

Which role may do what on each DocType is in the **Permissions** table of that DocType's page. Role-based access to the Desk app itself is decided by `coale_guardaops.utils.check_app_permission`, which allows Administrator and holders of `System Manager`, `GuardForce Guard`, `GuardForce Site Supervisor`, `GuardForce Ops Manager`, `GuardForce Country Manager`, `GuardForce Regional Director` or `GuardForce Admin`. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Hooks on stock DocTypes

`hooks.py` registers these `doc_events`:

| DocType | Event | Handler | Effect |
|---|---|---|---|
| Employee | `on_update` | `coale_guardaops.events.employee.on_update` | Creates a purchase request for the guard kit (below). |
| Occurrence | `on_update` | `coale_guardaops.utils.translation.enqueue_translation` | Queues English/French translation. Own DocType, listed for completeness. |
| Client Site | `on_update` | same | Same. Own DocType. |

### Employee `on_update`: guard-kit Material Request

Every save of an Employee runs `events.employee.on_update`. It acts only when all of these hold:

1. The Employee **Status** is `Active`.
2. No [Guard Asset Issue](guard-asset-issue.md) with status `Issued` exists for the employee.
3. A [Guard Kit](guard-kit.md) exists for the employee's company, or else a kit with an empty company.
4. The kit has at least one [Kit Item](kit-item.md).

Then it creates a **Material Request** of type `Purchase` for the company, schedule date today, one row per kit item (item code, quantity, schedule date today, and `warehouse` read from the Company's `default_warehouse`), inserts it with `ignore_permissions=True` and shows `Material Request {0} created for guard kit provisioning`. It does not create a Guard Asset Issue and does not check whether it already created a request for this employee, so a repeat save of an Active employee whose kit has not been issued creates another request. A save with status other than `Active`, or a company without a kit, does nothing.

> **Known issue:** with the stock ERPNext in the sandbox, saving an Active Employee for whom steps 1 to 4 hold fails because the stock **Company** DocType has no `default_warehouse` field (its only similar field is `default_warehouse_for_sales_return`; checked in the installed `erpnext/setup/doctype/company/company.json`). The save is rejected with a database error `Unknown column default_warehouse`. Until the hook is fixed, either do not define a Guard Kit for the company, or define the kit only after the employees are Active. See [Troubleshooting](../administration/troubleshooting.md).

## Writes to other stock DocTypes

| Stock DocType | Written by | When | Notes |
|---|---|---|---|
| Attendance | `GuardDeployment.sync_attendance` | At check-out | If no Attendance exists for the employee, date and company, inserts and submits one: status `Present`, the deployment's date, company and shift, and `face_verified`. If one exists, nothing is created and `attendance_synced` is only set in memory (see [Guard Deployment](guard-deployment.md)). |
| Item | `api.billing.get_or_create_guard_service_item` | During billing | Creates the item `GUARD-SERVICE` (name `Guard Service`, group `Services`, not a stock item) if missing. |
| Sales Invoice | `api.billing.generate_invoices` | Called by code or the API only | **Known issue:** fails with `Unknown column 'reference_name'` because the unbilled-deployments query selects `reference_name` from `tabSales Invoice Item`, which has no such column. Nothing in Desk calls it. See [Roster-to-invoice billing](../workflows/roster-to-invoice-billing.md). |
| Material Request | `events.employee.on_update` | On Employee save | See above. |

## Patches

`patches.txt` lists one patch, `coale_guardaops.patches.v1_1.backfill_translation_fields`. On migrate it loops over the translatable fields (`Occurrence`: `description`, `resolution_notes`; `Client Site`: `special_requirements`), copies each non-empty value into the matching `<field>_en` column without changing the modified time, and queues `translate_fields_async` on the `long` queue for every such record. It assumes the source text is English; the background job then detects the actual language and rewrites the `_en` and `_fr` pair. See [Translation](../administration/translation.md).

## Shipped but not stock-DocType changes

The app also ships a Workspace (`GuardForce Operations`), a workspace sidebar, desktop icons, six Number Cards (Active Sites, Guards on Duty, No Shows Today, Open Occurrences, Pending Asset Issues, Standby Available) and four Dashboard Charts (Daily Deployments, Deployment Status Distribution, Occurrence Status Distribution, Occurrences by Severity). They are standard documents of the module, imported on migrate; they are not Custom Fields.

## Related pages

- [Reference overview](README.md)
- [Guard Deployment](guard-deployment.md)
- [Guard Kit](guard-kit.md)
- [Guard Asset Issue](guard-asset-issue.md)
- [Troubleshooting](../administration/troubleshooting.md)
