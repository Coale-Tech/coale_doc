---
title: Audit GL Entry
order: 180
---

An Audit GL Entry is the audit review record for a single ERPNext General Ledger entry that was sampled or flagged for testing. It stores the GL entry's key values, a risk score, an anomaly type, findings and the review and acknowledgement trail. Records are created by the GL sampling engine or by the analysis functions, and auditors review them against the underlying voucher.

**Module:** Audit. **Kind:** submittable, tracks changes, import allowed.

## Naming

Naming series (`naming_series` field), default `AUD-GL-.YYYY.-`.

Title field: `gl_entry_link`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select | v |  | `AUD-GL-.YYYY.-` |  |

### Entry

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **GL Entry** | `gl_entry_link` | Link | v |  | -> `GL Entry` | Required; unique among non-cancelled Audit GL Entries. List view. |
| **Posting Date** | `posting_date` | Date | v |  |  | Fetched from `gl_entry_link.posting_date`. List view. |
| **Account** | `account` | Link | v |  | -> `Account` | Fetched from `gl_entry_link.account`. List view. |
| **Debit Amount** | `debit_amount` | Currency |  |  | Company | Read-only. Fetched from `gl_entry_link.debit`. |
| **Credit Amount** | `credit_amount` | Currency |  |  | Company | Read-only. Fetched from `gl_entry_link.credit`. |

### Analysis

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Score** | `risk_score` | Percent |  | `0` |  | 0 to 100; 50 when created by analyze_gl_entry, set manually otherwise. |
| **Anomaly Type** | `anomaly_type` | Select |  |  | `Unusual Amount`, `Round Figure Anomaly`, `Duplicate Entry`, `Timing Anomaly`, `Unusual Account Combination`, `Missing Documentation`, `Violation of Policy`, `Other` | Classification of the anomaly; optional. |
| **Findings** | `findings` | Text |  |  | Email |  |
| **Analyzed By (Agent)** | `analyzed_by` | Link | v |  | -> [Agent Configuration](agent-configuration.md) | Required Agent Configuration that created or analysed the entry; the sampling engine uses the first Agent Configuration when none is passed. |
| **Analysis Date** | `analysis_date` | Datetime | v | `Today` |  | Defaults to the creation time. |
| **Status** | `status` | Select | v | `Pending` | `Pending`, `Reviewed`, `Acknowledged` | Pending, Reviewed or Acknowledged; also used as the test outcome in the GL Sample Review report. List view. |
| **Voucher Type** | `voucher_type` | Link |  |  | -> `DocType` | Read-only. Fetched from `gl_entry_link.voucher_type`. |
| **Voucher No** | `voucher_no` | Dynamic Link |  |  | DocType named in `voucher_type` | Read-only. Fetched from `gl_entry_link.voucher_no`. |
| **Party** | `party` | Data |  |  |  | Read-only. Fetched from `gl_entry_link.party`. |
| **Cost Center** | `cost_center` | Link |  |  | -> `Cost Center` | Read-only. Fetched from `gl_entry_link.cost_center`. |

### Analysis - Reference Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Reference Type** | `reference_type` | Link |  |  | -> `DocType` | Read-only. Fetched from `gl_entry_link.against_voucher_type`. |
| **Reference Name** | `reference_name` | Dynamic Link |  |  | DocType named in `reference_type` | Read-only. Fetched from `gl_entry_link.against_voucher`. |

### Review - Review and Acknowledgment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Remarks** | `audit_remarks` | Small Text |  |  |  | For samples drawn before the custom fields existed, holds a tag of the form ENG:<engagement>\|STRAT:<strategy>. |
| **Reviewed By** | `reviewed_by` | Link |  |  | -> `User` | Set automatically when Status becomes Reviewed. |
| **Reviewed Date** | `reviewed_date` | Datetime |  |  |  |  |
| **Acknowledged By** | `acknowledged_by` | Link |  |  | -> `User` | Set automatically when Status becomes Acknowledged. |
| **Acknowledged Date** | `acknowledged_date` | Datetime |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> [Audit GL Entry](audit-gl-entry.md) | Read-only. Not copied. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v |  |  | v | v | v |
| Audit Manager | v | v | v |  | v |  |  | v | v | v |
| Auditor | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `GL Entry` (stock Frappe/ERPNext DocType): via `gl_entry_link`
- `Account` (stock Frappe/ERPNext DocType): via `account`
- [Agent Configuration](agent-configuration.md): via `analyzed_by`
- `DocType` (stock Frappe/ERPNext DocType): via `voucher_type`, `reference_type`
- `Cost Center` (stock Frappe/ERPNext DocType): via `cost_center`
- `User` (stock Frappe/ERPNext DocType): via `reviewed_by`, `acknowledged_by`
- [Audit GL Entry](audit-gl-entry.md): via `amended_from`

## Behaviour

- The GL Entry must exist (`GL Entry {0} does not exist`) and only one non-cancelled Audit GL Entry may exist per GL Entry (`An Audit GL Entry already exists for GL Entry {0}`).
- Risk Score must be between 0 and 100 (`Risk Score must be between 0 and 100`); the form script also resets an out-of-range value to 0 after showing the same message.
- Analysis Date is set to the current time when empty.
- When Status is Reviewed and Reviewed By is empty, Reviewed By is set to the current user and Reviewed Date to now; when Status is Acknowledged and Acknowledged By is empty, Acknowledged By and Acknowledged Date are set the same way.
- Posting date, account, debit, credit, voucher type, voucher number, party, cost center and reference are fetched from the linked GL Entry.
- The submit and cancel handlers (`update_gl_entry_audit_status`, `clear_gl_entry_audit_status`, `create_notification`) are present and contain no logic.
- Form buttons on a submitted entry: Status > Mark as Reviewed (when Pending) and Status > Acknowledge (when Reviewed). Each sets Status plus the matching user and timestamp fields and saves. On any entry with a GL Entry, Actions > View GL Entry and Actions > View Voucher open the related documents.
- The risk score is shown in red from 70, orange from 40, and a status indicator colours Pending orange, Reviewed blue and Acknowledged green.
- Whitelisted functions: `get_gl_entry_details`, `analyze_gl_entry`, `bulk_analyze_gl_entries`, `get_high_risk_audit_entries`, `get_audit_summary_by_account` and `update_audit_status` (see the API page). `analyze_gl_entry` creates an entry with Status Pending and a default Risk Score of 50.
- The sampling engine (`mkaguzi.api.gl_sampling`) creates entries in bulk and tags them with the engagement and sampling strategy (see the GL sampling workflow).

## Related pages

- [Reference index](README.md)
