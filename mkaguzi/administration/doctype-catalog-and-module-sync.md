---
title: DocType catalog and module sync
order: 50
---

The [Audit Doctype Catalog](../reference/audit-doctype-catalog.md) is Mkaguzi's list of DocTypes it knows how to audit, each with a category, a risk level, triggers and rules. The [Module Sync Status](../reference/module-sync-status.md) record tracks when the catalog was last refreshed. This page explains how to fill the catalog by discovery, how to edit entries, how to run and read a sync, and what the catalog does and does not control.

## Prerequisites

- **System Manager** or **Auditor** (read, write, create, delete on the catalog, the Audit Integrity Report and Module Sync Status); **Accounts User** and **HR User** can read.
- Discovery and sync are run through the API, with an API key and secret for a user that has write permission on the catalog and on Module Sync Status.

## What the catalog does and does not do

The catalog describes DocTypes. It does not decide which documents produce [Audit Trail Entry](../reference/audit-trail-entry.md) records: that list is fixed in the app (see [Audit trail and integrity](../workflows/audit-trail-and-integrity.md)). Its triggers and rules are stored for reference and for the integrity checks, and are not evaluated against live documents.

## 1. Discover DocTypes

1. Call `mkaguzi.integration.discovery.discover_doctypes` (POST, no arguments). It needs write permission on the catalog; otherwise the result is `Not permitted`.

```
POST https://<your-site>/api/method/mkaguzi.integration.discovery.discover_doctypes
Authorization: token <api_key>:<api_secret>
```

2. Read the response: `{"success": true, "discovered": <count>, "failed": <count>}`. On an error it is `{"success": false, "error": "<reason>"}`.
3. Open **Internal Audit** > **Settings** > **Audit Doctype Catalog**. The list shows one entry per DocType.

Discovery visits every non-child DocType except the catalog itself. A DocType that is not yet in the catalog gets a new entry. For one that already exists only **Module** and **Last Discovered** are refreshed, so your edits to category, risk, triggers and rules are kept.

How a new entry is classified:

| Property | Rule |
|---|---|
| **Audit Category** | A fixed list of known DocTypes first; then the module (Accounts is Financial, HR is HR, Stock is Inventory, Buying is Procurement); then any name containing User, Role or Permission is Access; the rest General |
| **Risk Level** | High when any risk factor is found on the DocType (for example a sensitive field), otherwise Low |
| **Is Active** | On for Financial, Payroll and Access categories, for submittable DocTypes and for DocTypes with critical fields |
| **Audit Triggers** | `after_insert` and `on_update` for all; `on_submit` and `on_cancel` for submittable DocTypes; `validate` for Journal Entry, Payment Entry and Salary Slip; `before_save` for User and Role |

**Notes.** Discovered triggers carry no **Trigger Condition**; the integrity check **Audit Triggers Configuration** reports a violation whenever active discovered triggers exist, so read that result with this in mind (see [Audit trail and integrity](../workflows/audit-trail-and-integrity.md)).

## 2. Create or edit a catalog entry

1. In **Audit Doctype Catalog** press **New**.
2. Fill **DocType Name** (link to a DocType), **Module**, **Description**, **Audit Category** (`Financial`, `HR`, `Inventory`, `Procurement`, `Access`, `General`), **Risk Level**, **Is Active** and **Auto Discover**.
3. On the triggers table add at least one **Audit Triggers** row: **Trigger Type** (`on_update`, `on_submit`, `on_cancel`, `on_trash`, `validate`, `before_save`, `after_insert`) and **Trigger Condition**.
4. Optionally add **Fields to Audit** and **Audit Rules** (condition, action `Alert`, `Block`, `Log`, `Escalate` or `Ignore`; default `Log`), and the **Field Mapping** and **Relationships** text.
5. Save. A line `<now>: Updated by <user>` is appended to **Change Log** on every save, and **Schema Version** and **Last Synced** are kept on the record.

Messages on save:

| Message | Cause | Fix |
|---|---|---|
| `DocType '<name>' does not exist` | **DocType Name** points to a DocType that is not installed. | Pick an existing DocType. |
| `At least one audit trigger must be defined` | The triggers table is empty. | Add a row. |
| `All audit rules must have a type and condition` | A rule row is missing one of them. | Complete or delete the row. |

Audit rules and their actions (`Alert`, `Block`, `Escalate`) are reference information that you record; no automatic action depends on them.

### Catalog summary

`mkaguzi.mkaguzi.doctype.audit_doctype_catalog.audit_doctype_catalog.get_catalog_summary` returns the number of active and inactive entries, and the number of active entries by **Audit Category** and by **Risk Level**. It needs read permission; otherwise `Not permitted`.

## 3. Module Sync Status

A Module Sync Status record per module shows when the catalog sync last ran and how it went.

1. Open **Internal Audit** > **Settings** > **Module Sync Status** and press **New**.
2. Enter **Module Name** and keep **Sync Type** as `Doctype Catalog` (the only option).
3. Choose **Sync Frequency**: `Real-time`, `Hourly`, `Daily` (default), `Weekly`, `Monthly` or `Manual`.
4. Save. **Sync Status** starts as `Never Synced`.

Run the sync through the API:

```
POST https://<your-site>/api/method/mkaguzi.mkaguzi.doctype.module_sync_status.module_sync_status.run_module_sync
Authorization: token <api_key>:<api_secret>
Content-Type: application/json

{"module_name": "Accounts", "sync_type": "Doctype Catalog"}
```

The method needs write permission on Module Sync Status (`Not permitted` otherwise). It sets **Sync Status** to `In Progress`, runs the full discovery from step 1 for all DocTypes, and then sets `Success`, or `Partial Success` when some DocTypes failed. The reply is `Sync completed for <module>` with the status and the processed and failed counts. An unknown type returns `Unknown sync type: <type>`; an error returns `Sync failed: <reason>`.

Fields the record keeps:

| Field label | Meaning |
|---|---|
| **Last Sync Date**, **Sync Status**, **Next Sync Due** | Result and next due time |
| **Records Processed**, **Records Failed**, **Error Count**, **Warning Count**, **Success Rate** | Counts and the calculated rate |
| **Last Sync Errors**, **Sync Details**, **Change Log** | Text |
| **Sync History** | Table of **Sync History Entry** rows, one appended for each Success, Failed or Partial Success |

On every save: **Success Rate** is processed divided by processed plus failed times 100; **Next Sync Due** is **Last Sync Date** plus one hour, day, week or month for Hourly, Daily, Weekly and Monthly (Real-time clears it, Manual leaves it); and `<now>: Status updated to <status> by <user>` is added to **Change Log**.

### Other helper methods

| Method | Purpose |
|---|---|
| `mkaguzi.mkaguzi.doctype.module_sync_status.module_sync_status.get_sync_dashboard` | Totals by status, plus up to 10 syncs that are due |
| `mkaguzi.api.audit_api.sync_all_modules(force_sync)` | Runs every module's sync; skips modules synced within the last hour (`{status: 'skipped', message: 'Recently synced'}`) unless `force_sync` is true |
| `mkaguzi.api.audit_api.get_system_status` | Returns an overview of audit configuration and sync figures |

> **Unverified:** `sync_all_modules` and the dashboard figures in `get_system_status` read or write some field names that are not defined on Module Sync Status and the catalog (for example an audit-enabled flag). The result may leave some figures out or show zero. The catalog and `run_module_sync` itself do not depend on them.

**Notes.** Start a sync through the API, yourself or from an integration. **Sync Frequency**, **Enable Auto Sync** and **Sync Interval (Hours)** in [Mkaguzi Settings](../getting-started/mkaguzi-settings.md), and **Sync Alert Recipients**, are reference settings that no job depends on.

## Background behaviour

- Discovery and sync run inside the API request, so a site with many DocTypes keeps the request open until it completes.
- The daily reconciliation job is a separate job that does not use the catalog (see [Scheduled jobs](scheduled-jobs.md)).

## How to verify

1. Call `discover_doctypes` on a sandbox and open the catalog. Journal Entry should appear with **Audit Category** `Financial`, **Is Active** ticked and triggers including `on_submit`.
2. Create a Module Sync Status for module `Accounts`, run `run_module_sync`, and reload the record. **Sync Status** is `Success` and **Sync History** has a new row.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| `Not permitted` | The API user lacks write (or read) permission on the DocType. | Use a user with the right role. |
| `Unknown sync type: <type>` | The type is not `Doctype Catalog`. | Use `Doctype Catalog`. |
| `Sync failed: <reason>` | An error during discovery. | Read the reason and **Error Log**. |
| `DocType '<name>' does not exist` | See section 2. | Pick an installed DocType. |
| `At least one audit trigger must be defined` | See section 2. | Add a trigger row. |
| `All audit rules must have a type and condition` | See section 2. | Complete the rule. |
| Integrity check reports violations on triggers | Discovered triggers have no condition. | See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md). |

## Related pages

- [Audit trail and integrity](../workflows/audit-trail-and-integrity.md)
- [Scheduled jobs](scheduled-jobs.md)
- [API reference](../developer/api-reference.md)
- [Troubleshooting](troubleshooting.md)
