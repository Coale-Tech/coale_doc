---
title: Audit trail and integrity
order: 20
---

Mkaguzi keeps its own evidence trail of what happens to the business documents it watches, and of what happens to its own audit records. This page explains the automatic [Audit Trail Entry](../reference/audit-trail-entry.md) records, how an auditor reviews them, the status-change comments and archive copies Mkaguzi adds to audit documents, the [Audit Doctype Catalog](../reference/audit-doctype-catalog.md), the integrity checks that produce an [Audit Integrity Report](../reference/audit-integrity-report.md), the [Module Sync Status](../reference/module-sync-status.md) record, and the daily reconciliation job.

## Goal

- See who created, submitted or cancelled a watched document, and when.
- Filter the trail by risk and mark entries as reviewed.
- Know which audit records add comments or archive copies automatically.
- Run an integrity check and read the report it produces.

## Prerequisites

- Roles: **Auditor** can read Audit Trail Entries; **Audit Manager** can read and write; **Quality Reviewer** can create, write and read; **System Manager** has full access and is the only role that can delete (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
- For the Audit Doctype Catalog, Audit Integrity Report and Module Sync Status: **System Manager** and **Auditor** have read, write, create and delete; **Accounts User** and **HR User** have read access.
- Running integrity checks, discovery and module sync is done through the API (steps 5 to 7); you need create permission on Audit Integrity Report, write permission on the Audit Doctype Catalog, and write permission on Module Sync Status respectively.

## 1. How an Audit Trail Entry is created

You do nothing; Mkaguzi listens to document events.

1. A user creates, submits or cancels a watched document in ERPNext or HRMS.
2. Mkaguzi writes one Audit Trail Entry: **Source DocType**, **Source Document**, **Operation**, **User** (the session user), **Timestamp** (now), **Module**, **Changes** (`<DocType> <OPERATION>: <name>`), **Risk Level** and **Requires Review**. **Status** starts as `Open`.
3. For high-risk creations it also adds a Comment to the source document: `Audit Tracking: <DocType> <name> was created by <user>. Risk Level: HIGH`.

Watched documents:

| Event | DocTypes |
|---|---|
| Creation (21) | GL Entry, Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Employee, Salary Slip, Salary Structure, Leave Application, Attendance, Expense Claim, Stock Entry, Stock Reconciliation, Item, User, Role, User Permission |
| Submission and cancellation (14) | Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Salary Slip, Leave Application, Attendance, Expense Claim, Stock Entry, Stock Reconciliation |

Module is taken from the source DocType: Financial (GL Entry, Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order), HR (Employee, Leave Application, Attendance, Expense Claim), Payroll (Salary Slip, Salary Structure), Inventory (Stock Entry, Stock Reconciliation, Item, Delivery Note, Purchase Receipt), Access (User, Role, User Permission).

If writing the entry fails (for example the user lacks create permission on Audit Trail Entry), the error goes to the **Error Log** and the source document is saved normally. The trail never blocks business work.

Risk rules:

| Case | Risk Level |
|---|---|
| Creation of Journal Entry, Payment Entry, Salary Slip, User or Role | High |
| Creation of GL Entry, Sales Invoice, Purchase Invoice or Employee | Medium |
| Creation of anything else | Low |
| Submit or cancel: a cancel | High |
| Submit or cancel: User, Role, Salary Slip or Payment Entry | Medium |
| Submit or cancel: amount above 100,000 (first non-empty of `total`, `grand_total`, `paid_amount`, `received_amount`, `debit`, `credit`, `amount`) | Medium |
| Submit or cancel: anything else | Low |

**Requires Review** is ticked for High and Medium submit and cancel entries. A source-document comment is also added when the document is high risk, when it is a Payment Entry, Journal Entry, Sales Invoice or Purchase Invoice with an amount above 10,000, or when it is a User, Role or User Permission.

## 2. Review the trail

1. Open **Internal Audit** > **Integration** > **Audit Trail Entry** (also a shortcut on the workspace). The list shows entries newest first.
2. Filter by **Source DocType**, **User**, **Module**, **Risk Level**, **Requires Review** or **Status**.
3. Open an entry and read **Source Document**, **Operation**, **User**, **Timestamp**, **Risk Level** and **Risk Score**.
4. When you have looked at the source document, set **Status** to `Reviewed` and save. A user with write permission can also call the whitelisted method `mkaguzi.integration.doctype.audit_trail_entry.audit_trail_entry.mark_as_reviewed` with the entry name; without permission the message is `You don't have permission to update Audit Trail Entries`.

**Status** values are `Open` (default), `Reviewed`, `Closed` and `Archived`; only `Reviewed` is set by a method, the other two are manual. The method `get_high_risk_entries` returns open entries with a level of High or Critical, and `get_audit_trail_entries` returns the entries for one source document.

### How the Risk Score is calculated

When **Risk Score** is empty the entry computes it on save: 50 plus an operation weight plus a module weight plus a level weight, capped at 100. After the score is set, an entry with **Requires Review** ticked and a level of Low or Medium is raised to High.

| Operation | Weight | Module | Weight | Risk Level | Weight |
|---|---|---|---|---|---|
| DELETE | 100 | Access | 35 | Critical | 50 |
| SUBMIT | 80 | Financial | 30 | High | 30 |
| CANCEL | 70 | Payroll | 25 | Medium | 15 |
| UPDATE | 60 | Inventory | 20 | Low | 5 |
| CREATE | 40 | HR | 15 | | |
| RENAME | 30 | Other | 10 | | |

### Naming and clean-up on save

- The record name is `AT-<OPERATION>-<first 20 characters of the DocType, spaces replaced by hyphens>-<timestamp>-<random 4 digits>`, for example `AT-CREATE-Journal-Entry-20260115103000123456-4821`. A missing operation or DocType gives `AT-ENTRY`.
- **Old Values**, **New Values** and **Changes** that are not valid JSON are replaced with `{}` on the next save. The automatic **Changes** text is plain text, so it is replaced by `{}` the next time someone saves the entry by hand.
- Save messages: `Warning: Source document <DocType> <name> may not exist` (a warning, for an operation other than DELETE); `Invalid operation: <value>` for an operation outside CREATE, UPDATE, DELETE, SUBMIT, CANCEL and RENAME; an invalid **Risk Level** is reset to Low.
- Delete: only a System Manager can delete an entry. Others see `Only System Manager can delete Audit Trail Entries`.

**Notes.** The trail records creation, submission and cancellation. For edits and deletions of business documents use the standard document version history and the Deleted Document list. The record has no hash or signature field: tamper evidence comes from the restricted delete permission and from the standard version history, and "integrity" in Mkaguzi means the consistency checks in step 5. Enter **IP Address** and **User Agent** yourself if you want them recorded. **Synced** is reference information only. The list of watched documents is fixed in the app, and **Enable Audit Trail** in Mkaguzi Settings is a reference setting. The app does not mark personal data fields on these records, so a Personal Data Deletion Request does not erase audit evidence.

## 3. Status-change comments

When the value of the following fields changes on a saved document, Mkaguzi adds an Info comment to its timeline, for example `Finding Status changed from <strong>Open</strong> to <strong>Action in Progress</strong>`.

| DocType | Field | Label used in the comment |
|---|---|---|
| [Audit Finding](../reference/audit-finding.md) | **Finding Status** | Finding Status |
| [Risk Assessment](../reference/risk-assessment.md) | **Status** | Status |
| [Audit Engagement](../reference/audit-engagement.md) | **Status** | Status |
| [Audit Universe](../reference/audit-universe.md) | **Residual Risk Rating** | Risk Rating |
| [Audit Report](../reference/audit-report.md) | **Report Status** | Status |
| [Agent Execution Log](../reference/agent-execution-log.md) | **Status** | Status |

An empty previous value shows as an em dash. New documents and unchanged values add nothing. If writing the comment fails, the save still succeeds and the failure is logged as `mkaguzi: log_status_change failed`.

Read these comments on the document's timeline, below the form. They record the user and the time, which makes them a lightweight status history.

## 4. Archive copies on delete

When one of these is deleted, Mkaguzi first inserts an [Audit Archive](../reference/audit-archive.md) record: Audit Finding, Audit Report, Audit Engagement, [Working Paper](../reference/working-paper.md) or [Corrective Action Plan](../reference/corrective-action-plan.md).

| Archive field | Value |
|---|---|
| **Original DocType**, **Original Name** | What was deleted. |
| **Archived Data** | The full deleted document as JSON. |
| **Archived By**, **Archived On** | The deleting user and the time. |
| **Archive Reason** | `Deleted`. |

Open the archive from **Internal Audit** > **Audit Execution** > **Audit Archive**. Archive records are read-only: `Audit Archive records cannot be edited.` and `Audit Archive records cannot be deleted.`

## 5. Run an integrity check

An integrity check counts rows with missing required data. Start it through the API; the forms carry no button for it.

1. Call `mkaguzi.api.audit_api.run_integrity_check` with `check_type` set to `data`, `config` or `full` (default `full`), and optionally `target_module`. For example, from a REST client:

```
POST https://<your-site>/api/method/mkaguzi.api.audit_api.run_integrity_check
Authorization: token <api_key>:<api_secret>
Content-Type: application/json

{"check_type": "full"}
```

2. Read the response: the list of checks, a summary of `passed`, `failed`, `warnings` and `total`, and `overall_status` (`Passed` when nothing failed, otherwise `Failed`).
3. Open **Internal Audit** > **Settings** > **Audit Integrity Report**. A report titled `Integrity Check - <check type> - <timestamp>` has been created.

| `check_type` | Checks run |
|---|---|
| `data` | Audit GL Entry Validation, Doctype Catalog Completeness, Test Template Validation |
| `config` | Audit Triggers Configuration, Audit Rules Validation |
| `full` | All five |

| Check | Module key | Counts |
|---|---|---|
| Audit GL Entry Validation | `audit_trail` | Audit GL Entry rows with an empty debit amount, credit amount or posting date |
| Doctype Catalog Completeness | `discovery` | Audit Doctype Catalog rows with an empty DocType Name |
| Test Template Validation | `templates` | Audit Test Template rows with an empty Template Name |
| Audit Triggers Configuration | `hooks` | Active Audit Trigger rows with an empty Trigger Condition |
| Audit Rules Validation | `analyzer` | Active Audit Rule rows with an empty Condition |

`target_module` limits the run to checks whose module key matches. Each check runs one fixed count query. The result is `failed` with `Found N integrity violations` when the count is above zero, `passed` with `No integrity violations found` otherwise, or `error` when the database call fails (counted as failed).

The generated report has **Status** `Completed`, **Audit Period** set to today on both sides (`YYYY-MM-DD - YYYY-MM-DD`), a summary in **Executive Summary** such as `N passed, M failed, W warnings of T checks (module: X)`, and one row per check in the **Data Integrity Checks** table (**Status** Passed, Failed, Warning, Error or Skipped, and **Details**).

**Notes.** Discovered triggers carry no **Trigger Condition**, so the **Audit Triggers Configuration** check reports a violation whenever active discovered triggers exist; read that result with this in mind (see [DocType catalog and module sync](../administration/doctype-catalog-and-module-sync.md)).

## 6. Create or generate an Audit Integrity Report by hand

1. Open **Internal Audit** > **Settings** > **Audit Integrity Report** and press **New**.
2. Enter **Report Title**, **Report Type** (`Data Integrity`, `System Integrity`, `Process Integrity`, `Compliance Integrity` or `Full Audit`) and **Audit Period** in the form `Start - End`, for example `2026-01-01 - 2026-03-31`. A value that does not match shows `Invalid audit period format` (the underlying message is `Audit period must be in format 'Start - End'`).
3. Fill **Executive Summary**, **Findings Summary**, **Critical Findings** (links to [Audit Finding](../reference/audit-finding.md)), **Recommendations** and **Risk Assessment** on the **Summary** tab; **Detailed Findings** and **Data Integrity Checks** have their own tabs.
4. Move **Status** through `Draft`, `In Progress`, `Completed`, `Reviewed` and `Approved` by editing the field; no workflow controls it.

On every save a line `<now>: <status> by <user>` is added to **Change Log**. After the first save **Generated By** and **Generated On** are filled. The record name is a generated hash; the title shown is **Report Title**.

To generate a report in one call, use `mkaguzi.mkaguzi.doctype.audit_integrity_report.audit_integrity_report.generate_integrity_report` with `report_type` and `audit_period`. It needs create permission, creates the report in `In Progress`, fills it and sets `Completed`. Any failure gives `Report generation failed: <reason>`.

| Report type | What the generator adds |
|---|---|
| System Integrity | One High finding when disabled users have session records in the last 30 days. |
| Process Integrity | One Medium finding counting Audit Trail Entries from the last 90 days whose **Changes** text contains the words `approval` and `required`. |
| Compliance Integrity | One Low finding, `Compliance checks completed - no major issues found`. |
| Data Integrity | Runs the data integrity analysis. |
| Full Audit | Runs all four generators. |

**Notes.** Use `run_integrity_check` (step 5) for data checks. A **Data Integrity** or **Full Audit** report requested through `generate_integrity_report` can end with `Report generation failed: <reason>`.

## 7. Keep the catalog and module sync up to date

The [Audit Doctype Catalog](../reference/audit-doctype-catalog.md) lists which DocTypes Mkaguzi knows how to audit. Fill it automatically with `mkaguzi.integration.discovery.discover_doctypes`, or create a [Module Sync Status](../reference/module-sync-status.md) record (**Sync Type** `Doctype Catalog`) and run `mkaguzi.mkaguzi.doctype.module_sync_status.module_sync_status.run_module_sync` with that module name and sync type. The full detail, including how each catalog entry is classified, is on [DocType catalog and module sync](../administration/doctype-catalog-and-module-sync.md).

Catalog entries do not decide which documents produce Audit Trail Entries; that list is fixed (step 1).

## 8. Daily reconciliation

The scheduler runs `mkaguzi.integration.sync.daily_reconciliation` once a day. It asks the Financial agent to run `reconcile_gl` in `intelligent` mode for the last 30 days over all accounts of type Asset, Liability, Equity, Income and Expense. When the agent fails or raises an error, the job falls back to a basic reconciliation that returns `{status: success, method: basic, reconciled: 0}` and reads no ledger data. The run of the agent appears in the [Agent Execution Log](agents-and-ollama.md); the daily job itself creates no other record.

## Background behaviour

- The trail hooks run inside the save of the source document, so an entry exists as soon as the document is saved.
- Status comments and archive copies run on `on_update` and `on_trash` of the audit DocTypes in the table above.
- The catalog, integrity report and module sync records keep a **Change Log** (one appended line per save).

## How to verify

1. Create and save a Journal Entry in a sandbox company. Open **Audit Trail Entry** and find `Journal Entry` / `CREATE` with **Risk Level** `High`. The Journal Entry timeline carries the `Audit Tracking:` comment.
2. Change an Audit Finding's **Finding Status** and read the Info comment on its timeline.
3. Run `run_integrity_check` with `check_type` `config`. A new Audit Integrity Report appears with **Status** `Completed`.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| `Only System Manager can delete Audit Trail Entries` | A user without System Manager tried to delete an entry. | Ask a System Manager. Review entries instead of deleting them. |
| `Invalid operation: <value>` | **Operation** is outside the six allowed values. | Choose a valid value. |
| `You don't have permission to update Audit Trail Entries` | `mark_as_reviewed` called without write permission. | Use Audit Manager or Quality Reviewer. |
| `Invalid audit period format` | **Audit Period** is not `Start - End`. | Enter two dates separated by ` - `. |
| `Report generation failed: <reason>` | The generator hit an error. | Read the reason and the **Error Log**. |
| `Not permitted` | You called `discover_doctypes`, `run_module_sync` or `get_catalog_summary` without the needed permission. | Use a user with write (or read) permission on the DocType. |
| `Audit Archive records cannot be edited.` / `... deleted.` | Archive records are read-only. | None; the archive is permanent. |
| No Audit Trail Entry for a document | The DocType is not one of the watched ones, or only an edit happened. | See the watched-document table in step 1. |

More in [Troubleshooting](../administration/troubleshooting.md).

## Related pages

- [Agents and Ollama](agents-and-ollama.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Compliance management](compliance-management.md)
- [DocType catalog and module sync](../administration/doctype-catalog-and-module-sync.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- Reference: [Audit Trail Entry](../reference/audit-trail-entry.md), [Audit Archive](../reference/audit-archive.md), [Audit Integrity Report](../reference/audit-integrity-report.md), [Audit Doctype Catalog](../reference/audit-doctype-catalog.md), [Module Sync Status](../reference/module-sync-status.md)
