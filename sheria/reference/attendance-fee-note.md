---
title: Attendance Fee Note
order: 40
---

An **Attendance Fee Note** is an advocate's claim, with report, for attending a hearing. Approval creates a draft Purchase Invoice. The step-by-step flow, the error messages and the payment hand-off are in [Attendance fee notes](../workflows/attendance-fee-notes.md).

![Draft Attendance Fee Note](../images/attendance-fee-notes-02-draft.png)

## Statuses

| Status | Meaning | Who can edit |
|---|---|---|
| Draft | Being written by the lawyer. | Lawyer, Legal Admin |
| Submitted | Waiting for approval. | Legal Admin |
| Approved | Purchase Invoice created. | Legal Admin |
| Rejected | Returned with a reason. | Lawyer, Legal Admin |
| Paid | Purchase Invoice settled. | none |

## Buttons and methods

| Button | Whitelisted method (POST) | Returns |
|---|---|---|
| Submit for Approval | `submit_note(name)` | the new status |
| Approve | `approve_note(name)` | `{status, purchase_invoice}` |
| Reject | `reject_note(name, reason)` | the new status |

Rules: the fee is taken from the [Attendance Fee Rate](attendance-fee-rate.md) for the hearing type and is forced to that rate for lawyers; the hearing must be Completed or dated today or earlier; one note per hearing and lawyer; a lawyer can file only for themself and sees only their own notes.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Case Hearing | `case_hearing` | Link | Yes | Links to `Case Hearing`. |
| Lawyer | `lawyer` | Link | Yes | Links to `Employee`. |
| Status | `status` | Select |  | Options: `Draft`, `Submitted`, `Approved`, `Rejected`, `Paid`. Default: `Draft`. Read-only. |
| Fee Amount | `fee_amount` | Currency |  | Set from the Attendance Fee Rate for the hearing type; only a Legal Admin can change it. |
| Case | `case` | Link |  | Links to `Legal Case`. Read-only. Fetched from `case_hearing.case`. |
| Court | `court` | Link |  | Links to `Court`. Read-only. Fetched from `case_hearing.court`. |
| Hearing Date | `hearing_date` | Date |  | Read-only. Fetched from `case_hearing.hearing_date`. |
| Hearing Type | `hearing_type` | Data |  | Read-only. Fetched from `case_hearing.hearing_type`. |
| Attendance Report | `report` | Text Editor |  | What happened, the outcome and next steps. Required to submit. Attach the court order or cause list using Attachments. |
| Supplier | `supplier` | Link |  | Links to `Supplier`. Read-only. |
| Purchase Invoice | `purchase_invoice` | Link |  | Links to `Purchase Invoice`. Read-only. |
| Rejection Reason | `rejection_reason` | Small Text |  | Shown when `eval:doc.rejection_reason`. Read-only. |

## Naming and type

- DocType: `Attendance Fee Note` (module Legal Practice), standard.
- Naming: `AFN-.YYYY.-.#####`.
- Linked DocTypes: `Case Hearing`, `Employee`, `Legal Case`, `Court`, `Supplier`, `Purchase Invoice`.
- Title field: `lawyer`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## See also

[Attendance Fee Rate](attendance-fee-rate.md), [Case Hearing](case-hearing.md)
