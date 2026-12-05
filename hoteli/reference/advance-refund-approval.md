---
title: Advance Refund Approval
order: 10
---

An Advance Refund Approval is a request to return money that a guest or customer paid in advance for a [Hotel Reservation](hotel-reservation.md) or an [Event Booking](event-booking.md). A front desk user raises the request in the Desk, and a manager approves or rejects it. The requester cannot approve their own request. Every request is listed in the web app at **Refund Approvals** (`/Hotel/refunds`). The full process is in [Refund approvals](../workflows/refund-approvals.md).

![Advance Refund Approval form showing a pending cash refund of KES 2,000 with the reason and requested-by fields](../images/advance-refund-approval-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | Yes | Options: `ADV-REF-.YYYY.-`. Default `ADV-REF-.YYYY.-`. |
| Reference DocType | `reference_doctype` | Select | Yes | Options: `Hotel Reservation`, `Event Booking`. Default `Hotel Reservation`. |
| Reference Document | `reference_name` | Dynamic Link | Yes | Target DocType is in `reference_doctype`. |
| Hotel Reservation (Legacy) | `reservation` | Link | No | For backward compatibility with existing records. Link to **Hotel Reservation**. Hidden. |
| Guest/Customer Name | `guest_name` | Data | No | Fetched from Hotel Reservation or Event Booking customer. Read-only. |
| Refund Amount | `excess_amount` | Currency | Yes | The amount to return. |
| Refund Method | `refund_method` | Select | Yes | Options: `Cash Refund`, `Customer Credit`. |
| Status | `status` | Select | Yes | Options: `Pending`, `Approved`, `Rejected`. Default `Pending`. |
| **Details** *(section break)* | | | | |
| Reason for Refund | `reason` | Small Text | No | Why the refund is requested. |
| Manager Notes | `manager_notes` | Small Text | No | The approver's comment. The web app saves the text you type in the approve or reject dialog here. |
| Requested By | `requested_by` | Link | No | Link to **User**. Default `user`. Read-only. |
| Requested Date | `requested_date` | Datetime | No | Default `Today`. Read-only. |
| Approved By | `approved_by` | Link | No | Link to **User**. Read-only. Set when the status changes to Approved or Rejected. |
| Approved Date | `approved_date` | Datetime | No | Read-only. Set together with Approved By. |

## Naming, structure and links

Module `hoteli`. Naming: `naming_series:`, for example `ADV-REF-2026-00004`. Track changes is on (version history). Title field `guest_name`. Default sort `modified` DESC. Links to: **Hotel Reservation**, **Event Booking**, **User**.

![Advance Refund Approval list filtered to the records created by the documentation user](../images/advance-refund-approval-01-list.png)

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes |  |  | Yes | Yes | Yes | Yes | Yes |
| Accounts Manager | Yes | Yes |  |  | Yes |  | Yes | Yes |  |

Changing the status needs more than write permission. Only a user with the Accounts Manager or Hotel Manager role (or System Manager) can set a request to Approved or Rejected.

## Controller behaviour

**On save (validate):**

- The guest or customer name is filled from the reference document.
- The refund amount is checked against the reference document. For a Hotel Reservation it cannot exceed the total advance paid: `Refund amount cannot exceed total advance amount of {amount}`. For an Event Booking it cannot exceed the booking total: `Refund amount cannot exceed total booking amount of {amount}`.
- A new request must start as Pending: `A new refund request must be Pending`.
- Once a request is Approved or Rejected it is final: `A {status} refund can no longer be changed`.
- Moving a request from Pending to Approved or Rejected needs the Accounts Manager or Hotel Manager role: `You need one of these roles to do this: {roles}`.
- The user who created the request cannot decide it: `The requester cannot approve or reject their own refund request`.
- When the status changes, Approved By is set to the current user and Approved Date to the current time.

**After save (on update):**

- When the status becomes Approved, the refund is posted against the Hotel Reservation stored in the legacy **Hotel Reservation** field:
  - **Cash Refund** creates a Payment Entry of type Pay for the customer, mode "Cash", with the approval name as the reference number. The paid-to account is the company's first Cash account. If the company has none, the save stops with `No cash account found for company {company}`.
  - **Customer Credit** creates a Journal Entry that debits the "Customer Advances" account and credits the customer's receivable account. The save stops with `Customer Advances account not found for company {company}` when the account does not exist, and with `Customer Advances and customer receivable accounts must differ for company {company}` when both resolve to the same account.
  - A comment is added to the reservation with the refund details.
  - Any error is logged as "Refund Execution Error" and shown as `Failed to execute refund: {error}`; the status stays Pending.
- When the status becomes Approved or Rejected, the requester receives a Notification Log entry and a realtime `advance_refund_approval_update` event, which refreshes the refund list in the web app.

> **Unverified:** The Payment Entry and Journal Entry postings were not run in this sandbox, so the accounting entries above are described from the code.

**Desk form buttons.** While the request is Pending, a user with the Hotel Manager, Accounts Manager or System Manager role sees **Approve Refund** and **Reject Refund** under **Actions**. **Reject Refund** asks for a "Rejection Reason", which is saved in Manager Notes. The form header shows the reservation's advances, total and outstanding balance, and **View Reservation** under **Related**.

## Related pages

- [Refund approvals](../workflows/refund-approvals.md): request, approve and reject.
- [Event bookings and banquets](../workflows/events-and-banquets.md): cancelling an event with a refund request.
- [Event Booking](event-booking.md) and [Hotel Reservation](hotel-reservation.md).
- [Hotel Settings](hotel-settings.md).
