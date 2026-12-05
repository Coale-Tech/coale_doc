---
title: Refund approvals
order: 340
---

An [Advance Refund Approval](../reference/advance-refund-approval.md) is a request to return money a guest or customer has paid in advance. Someone requests it, and a different person with authority approves or rejects it. Only an approved request pays money out.

**Goal:** return excess advance payments only with a second person's approval, and keep a record of the decision.

**Who can do it:** any user with permission to create the record can request a refund. Moving a request to Approved or Rejected needs the Accounts Manager or Hotel Manager role, and **the person who requested a refund cannot approve or reject it**: `The requester cannot approve or reject their own refund request`. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- The advance must exist: for a stay, see [Check-out and folio invoicing](check-out-and-folio-invoicing.md); for an event, see [Events and banquets](events-and-banquets.md).
- Know whether the money goes back as cash (**Cash Refund**) or as a credit to the customer's account (**Customer Credit**).

## Steps

### 1. Request a refund

Open `/desk/advance-refund-approval` and click **Add Advance Refund Approval**.

1. Choose **Reference DocType** (Hotel Reservation or Event Booking) and the **Reference Document**. The guest or customer name is filled in.
2. Enter the **Refund Amount**, which must be above 0 and not more than the amount paid in advance.
3. Choose the **Refund Method**: **Cash Refund** or **Customer Credit**.
4. Enter the **Reason for Refund**.
5. Save. The status is **Pending**; **Requested By** and **Requested Date** are filled in.

![Advance Refund Approval list with pending and rejected requests](../images/advance-refund-approval-01-list.png)

![A pending refund request showing the reservation summary banner, amount, method and reason](../images/advance-refund-approval-02-form.png)

An event refund can also be requested from the web app when you cancel a booking with **Process Refund** ticked ([Events and banquets](events-and-banquets.md)).

### 2. Review the requests

Open **Finance > Refund Approvals** (`/Hotel/refunds`, headed **Refund Approvals**). The cards show Pending, Approved, Rejected and the Total Amount of approved refunds. Filter by **Status**, **Guest Name**, **From Date** and **To Date**. Each request shows the guest, the reference, the date, the **Refund Amount**, **Refund Method**, **Requested By**, the reason, and, once decided, the **Manager Notes** and "Rejected by {user} on {date}".

![Refund Approvals page with pending requests](../images/refund-approvals-01-refunds-list.png)

### 3. Approve or reject

1. On a **Pending** request click **Approve** or **Reject**. A dialog shows the guest, reference, amount, method and reason, and a **Manager Notes** box.
2. Add notes and click **Approve Refund** or **Reject Refund**.

![Approve Refund Request dialog with manager notes](../images/refund-approvals-02-approve-dialog.png)

You can also decide in Desk: **Approve Refund** and **Reject Refund** are in the Actions menu of a Pending request, and **Reject Refund** asks for a **Rejection Reason**.

## What the system does

- **Validation:** the refund cannot exceed the advance paid (for an event, the booking total). A new request must start as Pending, and an Approved or Rejected request is final.
- **Approval:** the status becomes **Approved** with **Approved By** and **Approved Date**, and the payout is executed: a **Cash Refund** posts a Payment Entry that pays the customer from the cash account; a **Customer Credit** posts a Journal Entry that credits the customer's advance account. The Payment Entry or Journal Entry is stored on the request.
- **Rejection:** the status becomes **Rejected**; no money moves.

> **Unverified:** the Payment Entry and Journal Entry postings were not run on the sample site, so the accounts used are described from the definition of the Advance Refund Approval and not from a posted entry.

## Verify

- The request leaves the **Pending** list and appears under **Approved** or **Rejected**, with the approver, date and notes.
- For an approved refund, the Payment Entry or Journal Entry is linked on the request and the customer's balance changes.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `The requester cannot approve or reject their own refund request` | Ask another manager to decide. |
| `Refund amount cannot exceed total advance amount of {amount}` | Lower the amount to what was paid in advance. For an event the limit is the booking total: `Refund amount cannot exceed total booking amount of {amount}`. |
| `A {status} refund can no longer be changed` | Approved and rejected requests are final; create a new request. |
| `Failed to execute refund: {reason}` | The payout could not be posted; the reason names the account or record to correct. The request stays Pending. |
| `Booking is already cancelled` | The event booking was already cancelled, so no new refund request is made from the cancel dialog. |
| `You need one of these roles to do this: {roles}` | Only Accounts Manager and Hotel Manager can decide a request. |

See also [Advance Refund Approval](../reference/advance-refund-approval.md), [Events and banquets](events-and-banquets.md) and [Hotel Reservation](../reference/hotel-reservation.md).
