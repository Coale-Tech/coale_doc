---
title: Electronic Collection
order: 230
---

An **Electronic Collection** is one incoming electronic payment, kept as an inbox record until a Bursar has matched it to a student's invoice and approved it. Records are created by the M-Pesa Paybill callback, never typed in by hand. The Bursar matches the payer's account reference to a Student ID, then approves; approval creates and submits an ERPNext **Payment Entry** into the account of the [Payment Channel](payment-channel.md). Nothing is posted until a Bursar approves. The whole process is on [Electronic collections](../workflows/electronic-collections.md).

![Electronic Collection form in state Matched with the match, reject and approve buttons](../images/electronic-collection-01-form.png)

![Electronic Collection list with status indicators](../images/electronic-collection-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Channel | `channel` | Link → Payment Channel | Yes | The channel the payment arrived on. Immutable. |
| Transaction Code | `transaction_code` | Data | Yes | The provider's transaction id (for M-Pesa, `TransID`). Unique: it is the idempotency key, so a repeated callback never creates a second record. Immutable. |
| Amount | `amount` | Currency | Yes | Amount received. Positive, at most two decimal places. Immutable. |
| Sender | `sender` | Data |  | Payer's name from the callback (first, middle and last name joined), or the phone number (`MSISDN`) when no name was sent. Immutable. |
| Account Reference | `account_reference` | Data | Yes | What the payer typed as the account number (`BillRefNumber`). `-` when blank. The match step compares it with Student IDs. Immutable. |
| Received At | `received_at` | Datetime | Yes | Provider transaction time (`TransTime`, East Africa Time) converted to the system time zone. Immutable. |
| Raw Payload | `raw_payload` | Code |  | The callback JSON exactly as received. Permission level 1: only System Manager and Bursar see and edit that level, and only a System Manager can create a record that contains one. Immutable. |
| Student | `student` | Link → Student |  | Filled by the match step. Must equal **Account Reference** exactly when the record is `Matched` or `Approved`. |
| Fees | `fees` | Link → Fees |  | The native Fees document being paid. Exactly one of **Fees** and **Sales Invoice** must be set on a matched record. |
| Sales Invoice | `sales_invoice` | Link → Sales Invoice |  | The Sales Invoice being paid (for example one created by a Fee Schedule). |
| Status | `status` | Select |  | Read-only. `New`, `Matched`, `Needs Review`, `Approved`, `Posted`, `Rejected`. Default `New`; on every save it is set equal to **Workflow State**. Shown in the list. |
| Workflow State | `workflow_state` | Link → Workflow State |  | Read-only. Default `New`. |
| Payment Entry | `payment_entry` | Link → Payment Entry |  | Read-only. The Payment Entry created on approval. |
| Approved By | `approved_by` | Link → User |  | Read-only. The Bursar whose approval posted the payment. |
| Approved On | `approved_on` | Datetime |  | Read-only. When it was posted. |
| Rejection Reason | `rejection_reason` | Small Text |  | Required to reject (`Rejection reason is required`). Filled by the **Reject** prompt. |

## Workflow

The fixture `finance_workflows/electronic_collection.json` installs the active workflow **Kenya Electronic Collection** (no email alerts, self-approval allowed). All six states have document status 0 and are editable by the Bursar.

| From | Action | To | Role |
|---|---|---|---|
| New | Match Collection | Matched | Bursar |
| New | Review Collection | Needs Review | Bursar |
| New | Reject Collection | Rejected | Bursar |
| Matched | Review Collection | Needs Review | Bursar |
| Matched | Approve Collection | Approved | Bursar |
| Matched | Reject Collection | Rejected | Bursar |
| Needs Review | Match Collection | Matched | Bursar |
| Needs Review | Reject Collection | Rejected | Bursar |

`Approved` is a transient state: as soon as a collection is saved as `Approved` the payment is created and submitted and the record moves on to `Posted`. `Posted` and `Rejected` have no outgoing transitions. Nobody can move a record to `Posted` directly (`Posting is only allowed through approval`).

## Buttons

Shown only to users with the Bursar role, on saved records:

| Button | Shown in states | Does |
|---|---|---|
| Match Exact Student ID | New, Needs Review, Matched | Runs the match (below). |
| Reject | New, Needs Review, Matched | Asks for a **Reason** (required), saves it as **Rejection Reason** and rejects. |
| Approve and Post Payment | Matched | Asks `Approve this collection and submit its Payment Entry to the ledger?`, then approves and posts. |

## Naming and linked DocTypes

- Name: `EDK-EC-#####`. Not submittable; track changes is on. Deleting is never allowed: `Collection inbox audit records cannot be deleted`.
- Links to Payment Channel, Student, Fees, Sales Invoice, Payment Entry, User. Referenced from Payment Entry by the read-only **Electronic Collection** custom field (see [Custom fields](custom-fields.md)).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Bursar | Yes | Yes | Yes |  | report, export, print |
| Head Teacher | Yes |  |  |  | report, export, print |
| System Manager | Yes | Yes | Yes |  | report, export, print |
| Bursar, permission level 1 (**Raw Payload**) | Yes | Yes |  |  | report, export, print |
| System Manager, permission level 1 | Yes | Yes |  |  | report, export, print |

Approving, rejecting and matching are server-side Bursar actions (`gate()` requires the Bursar role and write permission); a System Manager can read and edit the record but cannot run them unless they also hold Bursar. Roles are described on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

### Creation

A new record must be an unmatched inbox record (`Collections must enter as unmatched New inbox records`): state `New`, with no student, invoice, Fees or Payment Entry. A record with a **Raw Payload** can only be created by a System Manager. In practice the callback creates it (see below).

### Immutability

After the first save the original data (channel, transaction code, amount, sender, account reference, received time, raw payload) cannot change: `Original collection data is immutable`. The Payment Entry link and approval audit fields cannot be changed by hand: `Payment linkage and approval audit are maintained by the approval action`. A record in `Approved`, `Posted` or `Rejected` cannot be edited at all: `Final collection records are protected`.

### Match (`frappe_education_kenya.collections.match`)

Allowed from `New`, `Needs Review` and `Matched` (`Only unapproved collections can be matched`). It clears **Student**, **Sales Invoice** and **Fees**, then looks for a Student whose ID equals **Account Reference** exactly (an SQL collation that ignores case is not enough; `edu-stu-2026-00007` does not match). If a student is found, it looks for candidate targets of that student in the configured company and currency: submitted **Fees** of the student, and, when the student has a linked Customer, submitted non-return **Sales Invoices** of that Customer, each with an **outstanding amount at least equal to the collection amount**. Only when there is exactly one candidate in total is it set as the target. The state becomes `Matched` when a student and a target were set, otherwise `Needs Review` (including when the student was found but there are zero or several candidate invoices). The Education Settings Finance tab must be complete, otherwise a student match is rejected with `Configure company, currency, payment account, payment mode and cost center in Education Settings (Finance tab)`.

Matching also runs once automatically, as a background job on the `short` queue enqueued right after the callback record is created, so it needs a running bench worker. If no worker runs, records stay `New` until a Bursar presses **Match Exact Student ID**.

### Manual match

A record in `Needs Review` can be fixed by hand: fill **Student** with the student whose ID is in **Account Reference** and select one **Sales Invoice** (or **Fees**), save, then choose the workflow action **Match Collection**. On save in `Matched` or `Approved` the record is checked: `Account reference must exactly match Student ID`, `Select exactly one Fees or Sales Invoice target`, and the target must belong to the student, the school company and currency, be submitted with an outstanding balance (`Select a submitted target with an outstanding balance`). Do not press **Match Exact Student ID** afterwards, because it clears and recomputes the target. If the reference is a typo, you cannot set **Student** to a different student: the exact-match rule means the Bursar should reject the record and handle the payment manually in ERPNext.

### Approve and post

Only from `Matched` (`Match the student and invoice before approval`, `Only matched collections may be approved`). Saving the record as `Approved`:

1. checks the Bursar role and that the target is still valid;
2. creates a Payment Entry (Receive) for the full collection amount with **Paid To** = the channel's bank account, **Mode of Payment** = the channel's mode, **Reference No** = the transaction code, **Reference Date** = the received time, cost center from Education Settings, party = the student's Customer (Sales Invoice) or the Student (Fees), and the **Electronic Collection** link;
3. before submit, verifies it still equals the approved collection (`Payment differs from the approved collection`, `Payment references differ from the approved collection`; `Collection must be explicitly approved before posting`, `Payment channel is disabled`, `Collection already has a Payment Entry` for the other failure cases) and submits it, which posts to the ledger and sends the standard fee receipt SMS (see [Fees and billing](../workflows/fees-and-billing.md));
4. sets **Payment Entry**, **Approved By**, **Approved On** and moves the record to `Posted`.

A posted collection's Payment Entry cannot be cancelled: `Posted collection payments cannot be cancelled; use an authorised accounting reversal`.

### Reject

`This collection cannot be rejected` unless the state is `New`, `Matched` or `Needs Review`. A reason is mandatory. Rejecting does not refund or reverse anything at the provider; it only closes the inbox record.

## Related pages

- [Electronic collections](../workflows/electronic-collections.md)
- [Payment Channel](payment-channel.md)
- [Unmatched Collections report](../reports/unmatched-collections.md)
