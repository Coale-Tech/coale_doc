---
title: Module Sync Status
order: 520
---

A Module Sync Status record tracks the last synchronisation of one integration module: when it ran, how many records were processed or failed, the success rate, the next due time and a history of runs. Administrators use it to confirm that the Audit Doctype Catalog is up to date and to start a sync on demand.

**Module:** Mkaguzi. **Kind:** tracks changes.

![Module Sync Status list view with a sample record](../images/module-sync-status-01-list.png)

![Module Sync Status form, Details tab with sample data](../images/module-sync-status-02-form.png)

## Naming

Naming rule `default`.

Title field: `module_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Module Name** | `module_name` | Data | v |  |  | Title field; the name of the module being synchronised. List view. |
| **Sync Type** | `sync_type` | Select | v |  | `Doctype Catalog` | Required; the only option is Doctype Catalog. |
| **Last Sync Date** | `last_sync_date` | Datetime |  |  |  | Read-only; set when a sync starts. Read-only. |
| **Sync Status** | `sync_status` | Select |  | `Never Synced` | `Never Synced`, `Success`, `Failed`, `In Progress`, `Partial Success` | Default Never Synced; set by run_module_sync. |
| **Next Sync Due** | `next_sync_due` | Datetime |  |  |  | Read-only; calculated from Last Sync Date and Sync Frequency. Read-only. |
| **Sync Frequency** | `sync_frequency` | Select |  | `Daily` | `Real-time`, `Hourly`, `Daily`, `Weekly`, `Monthly`, `Manual` | Default Daily; drives Next Sync Due. |

### Sync Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Sync Details** | `sync_details` | Text Editor |  |  |  |  |

### Sync Statistics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Records Processed** | `records_processed` | Int |  |  |  | Read-only; set by run_module_sync from the number of DocTypes discovered. Read-only. |
| **Records Failed** | `records_failed` | Int |  |  |  | Read-only; set by run_module_sync from the number of DocTypes that failed. Read-only. |
| **Error Count** | `error_count` | Int |  |  |  | Read-only; copied into history rows as errors. Read-only. |
| **Warning Count** | `warning_count` | Int |  |  |  | Read-only; copied into history rows as warnings. Read-only. |
| **Success Rate** | `success_rate` | Percent |  |  |  | Read-only; percentage calculated on save. Read-only. |

### Error Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Last Sync Errors** | `last_sync_errors` | Text Editor |  |  |  | Read-only; filled when a sync fails. Read-only. |

### Sync History

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Sync History** | `sync_history` | Table |  |  | -> `Sync History Entry` (child table) | Table of Sync History Entry rows appended on save. Read-only. |
| **Change Log** | `change_log` | Text |  |  |  | Read-only; one line appended per save. Read-only. |

## Child tables

### Sync History Entry

Child table in field `sync_history` (**Sync History**).

Child table of Module Sync Status (field Sync History). Each row is a snapshot of one finished sync: date, status, records processed and failed, error and warning counts, and details.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Sync Date** | `sync_date` | Datetime | v |  |  |  |
| **Status** | `status` | Select | v |  | `Success`, `Failed`, `Partial Success`, `In Progress` |  |
| **Records Processed** | `records_processed` | Int |  | `0` |  |  |
| **Records Failed** | `records_failed` | Int |  | `0` |  |  |
| **Errors** | `errors` | Int |  | `0` |  | Copy of the parent's Error Count at the time of the save. |
| **Warnings** | `warnings` | Int |  | `0` |  | Copy of the parent's Warning Count at the time of the save. |
| **Details** | `details` | Text |  |  |  |  |

- Rows are appended by the parent's validate method whenever its status is Success, Failed or Partial Success; users do not normally add rows by hand.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Auditor | v | v | v | v | v | v | v |
| Accounts User | v |  |  |  |  |  |  |
| HR User | v |  |  |  |  |  |  |

## Behaviour

- Naming: no naming rule in the DocType JSON, so each record gets a generated hash name; the title shown is Module Name.
- On every save Success Rate is recalculated as `records_processed / (records_processed + records_failed) * 100`, or 0 when both are 0.
- On every save Next Sync Due is recalculated from Last Sync Date: plus one hour (Hourly), one day (Daily), one week (Weekly) or one month (Monthly); Real-time clears it; Manual leaves it unchanged.
- On every save a line `{now}: Status updated to {status} by {user}` is appended to Change Log.
- When Sync Status is Success, Failed or Partial Success the save appends one Sync History Entry row with Sync Date (Last Sync Date or now), status, records processed and failed, errors (from Error Count), warnings (from Warning Count) and details. Every save with one of those statuses adds another row.
- Whitelisted `mkaguzi.mkaguzi.doctype.module_sync_status.module_sync_status.run_module_sync(module_name, sync_type)` needs write permission (`Not permitted`). It gets or creates the record for the module name, sets Sync Status to In Progress and Last Sync Date to now, and saves. Sync Type `Doctype Catalog` runs the full discovery over all DocTypes of the site (not limited to the module name); any other value throws `Unknown sync type: {0}`. The status becomes Partial Success when any DocType failed, otherwise Success, and the function returns `{message: 'Sync completed for {module}', status, processed, failed}`. On an exception the status becomes Failed, Last Sync Errors holds the error and the call throws `Sync failed: {0}`.
- Whitelisted `get_sync_dashboard()` needs read permission and returns the totals of all, Success, Failed and In Progress records plus up to 10 `due_syncs` whose Next Sync Due falls within the next day and that are not In Progress.
- The API function `mkaguzi.api.audit_api.sync_all_modules` writes sync results into this DocType under different field names. > **Unverified:** it writes `last_sync`, `sync_status` values `success`, `skipped` and `error`, `error_message` and `sync_details`, while this DocType defines Last Sync Date, the statuses Never Synced, Success, Failed, In Progress and Partial Success, Last Sync Errors and a required Sync Type.

## Related pages

- [Reference index](README.md)
