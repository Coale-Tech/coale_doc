---
title: Audit Trail Entry
order: 490
---

An Audit Trail Entry is an immutable-by-convention log row that records that a business document was created, submitted or cancelled in ERPNext or HRMS. Mkaguzi creates it automatically from document events; auditors use it to see who did what and when, to filter high-risk activity and to mark entries as reviewed. It is the evidence base for the Integration section of the Internal Audit workspace and for the analyzer and integrity APIs.

**Module:** Integration. **Kind:** standard.

![Audit Trail Entry list view with a sample record](../images/audit-trail-entry-01-list.png)

![Audit Trail Entry form, Details tab with sample data](../images/audit-trail-entry-02-form.png)

## Naming

Naming rule `default`.

Title field: `source_document`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### Source Document

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Source DocType** | `source_doctype` | Data | v |  |  | The DocType of the document that triggered the entry. List view. |
| **Source Document** | `source_document` | Data | v |  |  | The name of the document that triggered the entry. List view. |
| **Operation** | `operation` | Select | v |  | `CREATE`, `UPDATE`, `DELETE`, `SUBMIT`, `CANCEL`, `RENAME` | One of CREATE, UPDATE, DELETE, SUBMIT, CANCEL or RENAME; the automatic hooks write CREATE, SUBMIT and CANCEL. List view. |
| **Module** | `module` | Select | v |  | `Financial`, `HR`, `Payroll`, `Inventory`, `Access`, `Other` | Select with Financial, HR, Payroll, Inventory, Access and Other. List view. |
| **Timestamp** | `timestamp` | Datetime | v |  |  | Set to the current time when the entry is created by a hook. List view. |
| **User** | `user` | Link | v |  | -> `User` | The session user at the moment of the event. List view. |

### Risk Assessment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Level** | `risk_level` | Select | v | `Low` | `Low`, `Medium`, `High`, `Critical` | Set by the risk rules above; forced to High when Requires Review is on and the level was Low or Medium. List view. |
| **Risk Score** | `risk_score` | Int |  |  |  | Read-only; calculated on validate only when empty, capped at 100. Read-only. |
| **Requires Review** | `requires_review` | Check |  | `0` |  | Set by the creating hook; High and Medium submit and cancel entries are flagged. List view. |
| **IP Address** | `ip_address` | Data |  |  |  | Read-only; no automatic hook fills it. Read-only. |
| **User Agent** | `user_agent` | Text |  |  |  | Read-only; no automatic hook fills it. Read-only. |

### Data Changes

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Old Values** | `old_values` | Code |  |  |  | Read-only. |
| **New Values** | `new_values` | Code |  |  |  | Read-only. |
| **Changes** | `changes` | Code |  |  |  | Plain text such as `Journal Entry CREATE: ACC-JV-2026-00001`; not valid JSON, so it is replaced with `{}` on the next save. Read-only. |

### Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Status** | `status` | Select |  | `Open` | `Open`, `Reviewed`, `Closed`, `Archived` | Open on creation; mark_as_reviewed sets Reviewed; Closed and Archived are manual values. |
| **Synced** | `synced` | Check |  | `0` |  | Check field; informational. |
| **Amended From** | `amended_from` | Link |  |  | -> [Audit Trail Entry](audit-trail-entry.md) | Read-only. Not copied. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v |  |  |  | v | v | v |
| System Manager | v | v | v | v | v | v | v |
| Auditor | v |  |  |  | v | v | v |
| Audit Manager | v | v |  |  | v | v | v |
| Quality Reviewer | v | v | v |  | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `user`
- [Audit Trail Entry](audit-trail-entry.md): via `amended_from`

## Behaviour

- Creation is automatic. `hooks.py` registers `mkaguzi.integration.sync.create_audit_trail_entry` on `after_insert` for 21 DocTypes: GL Entry, Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Employee, Salary Slip, Salary Structure, Leave Application, Attendance, Expense Claim, Stock Entry, Stock Reconciliation, Item, User, Role and User Permission.
- `mkaguzi.integration.sync.create_submit_cancel_trail_entry` is registered on `on_submit` and `on_cancel` for 14 of those DocTypes: Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Salary Slip, Leave Application, Attendance, Expense Claim, Stock Entry and Stock Reconciliation.
- Only creation, submission and cancellation are logged here. Edits and deletions are covered by the Frappe Version log and the Deleted Document list.
- Module is derived from the source DocType: Financial (GL Entry, Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order), HR (Employee, Leave Application, Attendance, Expense Claim), Payroll (Salary Slip, Salary Structure), Inventory (Stock Entry, Stock Reconciliation, Item, Delivery Note, Purchase Receipt), Access (User, Role, User Permission). Any other DocType maps to General and no entry is created.
- Risk level on creation: High for Journal Entry, Payment Entry, Salary Slip, User and Role; Medium for GL Entry, Sales Invoice, Purchase Invoice and Employee; Low for everything else. Submit and cancel entries use a second rule: a cancel or delete is High; User, Role, Salary Slip and Payment Entry are Medium; an amount above 100000 (first non-empty of total, grand_total, paid_amount, received_amount, debit, credit, amount) is Medium; otherwise Low. Requires Review is set when the level is High or Medium.
- Manual review comment: when the source document is high risk, or is a Payment Entry, Journal Entry, Sales Invoice or Purchase Invoice with an amount above 10000, or is a User, Role or User Permission, the hook also adds a Comment to the source document: `Audit Tracking: {doctype} {name} was created by {user}. Risk Level: {HIGH|MEDIUM|LOW}`.
- The entry is created with the session user as User, the current time as Timestamp, and Changes set to `{doctype} {operation}: {name}`. Creating the entry needs create permission on Audit Trail Entry; when the permission check fails the error is written to the Error Log and the source document's save is not blocked.
- Naming: the controller builds the name as `AT-{OPERATION}-{first 20 characters of the source DocType with spaces replaced by hyphens}-{YYYYmmddHHMMSSffffff}-{random 1000 to 9999}`, for example `AT-CREATE-Journal-Entry-20260115103000123456-4821`. When the operation or source DocType is missing the name is `AT-ENTRY`.
- Validation: when the source document no longer exists and the operation is not DELETE a warning is shown, `Warning: Source document {0} {1} may not exist`. An invalid Risk Level is reset to Low. An operation outside CREATE, UPDATE, DELETE, SUBMIT, CANCEL and RENAME throws `Invalid operation: {0}`.
- Risk score: when Risk Score is empty it is calculated as 50 plus an operation weight (DELETE 100, SUBMIT 80, CANCEL 70, UPDATE 60, CREATE 40, RENAME 30) plus a module weight (Access 35, Financial 30, Payroll 25, Inventory 20, HR 15, Other 10) plus a risk-level weight (Critical 50, High 30, Medium 15, Low 5), capped at 100. After the score is set, an entry with Requires Review on and a Low or Medium level is raised to High.
- Before every save, a value in Old Values, New Values or Changes that is not valid JSON is replaced with `{}`.
- Deletion: `Only System Manager can delete Audit Trail Entries` is thrown when anyone else tries to delete an entry.
- Whitelisted `get_audit_trail_entries(doctype, document_name, limit=100)` returns the entries for one source document. `get_high_risk_entries(limit=50)` returns open entries whose level is High or Critical. `mark_as_reviewed(entry_name)` needs write permission (`You don't have permission to update Audit Trail Entries`) and sets Status to Reviewed.
- There is no form script. The DocType has no hash or signature field; tamper evidence comes from the restricted delete permission and from Frappe's own document history.

## Related pages

- [Reference index](README.md)
