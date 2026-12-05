---
title: Check-out and folio invoicing
order: 40
---

Check-out closes the stay. The check-out page walks you through four steps: review the charges on the folio, settle the balance, record the room condition and key return, and finish. This page follows two worked stays: a three-night stay with an advance, an extra-charges invoice and a KRA-signed invoice, and a stay where the advance is bigger than the bill.

**Goal:** settle every invoice for the stay, release the room and close the reservation.

**Who can do it:** users with the Front Desk, Front Desk User, Hotel Reception or Hotel Manager role. Taking payment needs an open shift (see [Front desk shifts and handover](front-desk-shifts-and-handover.md)); if **Require Shift for Check-in** is on, check-out needs one too.

## Before you start

- The reservation is **Checked In** ([Check-in](check-in.md)).
- Any extra charges (laundry, services, restaurant bills posted to the room) are already on the folio ([Services and amenities](services-and-amenities.md), [Restaurant POS](restaurant-pos.md)).
- A mode of payment is set up for the shift's POS profile (Cash, M-Pesa Paybill, Card Terminal or similar).
- For KRA signing: the KRA eTIMS connection is configured; see [Hotel Settings](../getting-started/hotel-settings.md) and [Troubleshooting](../administration/troubleshooting.md).

## Steps

### 1. Open the check-out page and review the charges

1. On the in-house reservation click **Check Out** (`/Hotel/reservations/<id>/checkout`).
2. The **Charges** table lists each invoice for the stay with its status, total and outstanding amount, then the **Total**, **Paid**, **Advance on account** and **Balance due**. The card on the right repeats the balance and shows how much has been collected.

![Check-out, review charges: two draft invoices](../images/check-out-and-folio-invoicing-01-review-charges.png)

In this example the room invoice is 9,000 (three nights at 3,000) and a second invoice of 1,700 holds the extra charges, so the total is 10,700 and an advance of 8,000 leaves a balance of 2,700.

### 2. Merge draft invoices of the same customer

When more than one **draft** invoice belongs to the same customer, a notice offers **Merge 2 invoices**. Click it to fold the draft invoices into the primary invoice, so the guest gets one bill. Merged invoices are marked as merged and no longer count.

![After merging: one draft invoice for the full amount](../images/check-out-and-folio-invoicing-02-merged.png)

### 3. Submit the invoice

Click **Submit invoice**. A draft cannot be paid. After submitting, the status turns to **Submitted** and the **Payment method** section appears.

![Invoice submitted, payment method chosen](../images/check-out-and-folio-invoicing-03-submitted.png)

### 4. Take payment

1. Choose the payment mode (for example **Cash (Front Desk)**, **Mpesa Paybill** or **Card Terminal**) and click **Record payment**.
2. In the dialog, set **Paid Amount** to the **balance due** (2,700 in the example). The advance on account is applied to the invoice at check-out, so do not collect the full invoice total again. Click **Record Payment**.

![Record Payment dialog](../images/check-out-and-folio-invoicing-04-payment-dialog.png)

3. Open **More** to see the posting date, reference, remarks and the account the money is received into.

![Record Payment dialog, More section](../images/check-out-and-folio-invoicing-05-payment-dialog-more.png)

The payment is linked to your open shift, so it appears in the shift report and [Daily Operations Report](daily-operations-report.md).

After payment the card on the right reads **Balance settled** and **Room and key** unlocks.

![Balance settled](../images/check-out-and-folio-invoicing-06-balance-settled.png)

### 5. Record the room and key, sign with KRA, check out

1. Under **Room and key**, choose the **Room condition** (Good, Minor Damage, Major Damage or Needs Repair) and **Keys returned**. Add **Remarks** for housekeeping if needed.
2. Tick **Sign invoice with KRA** to send the invoice to KRA eTIMS and record the receipt on it. You may type the customer's tax ID, or leave it blank.
3. Click **Check out**.

![Room and key, with KRA signing ticked](../images/check-out-and-folio-invoicing-07-room-and-key.png)

4. The **Done** screen confirms the guest is checked out. **Print invoice** prints the bill; **Back to reservations** returns to the list.

![Guest checked out](../images/check-out-and-folio-invoicing-08-done.png)

### When the advance is larger than the bill

If the advance on account is greater than the invoice, the balance due is 0. Submit the invoice, record the room and key, and check out.

![Advance larger than the bill: draft invoice, balance 0](../images/check-out-and-folio-invoicing-09-excess-advance-review.png)

![Invoice submitted; balance settled by the advance](../images/check-out-and-folio-invoicing-10-excess-advance-submitted.png)

Hoteli allocates the advance to the invoice, flags the surplus for refund approval and shows a success message.

![Checked out, confirmation toast](../images/check-out-and-folio-invoicing-11-done-toast.png)

A manager then approves or rejects the refund; see [Refund approvals](refund-approvals.md) and [Advance Refund Approval](../reference/advance-refund-approval.md).

## What the system does

- **Invoices.** Every non-corporate invoice must be submitted and fully settled. Advances recorded against the reservation are allocated automatically to the submitted invoices. Corporate-group invoices may stay draft or unpaid, so they can be billed to the company later.
- **Excess advance.** Any advance not used is flagged for refund approval: `Excess advance payment of <amount> has been flagged for refund approval.`
- **KRA.** Signing is optional and best effort. If the KRA service is unreachable, check-out still completes and the invoice stays unsigned; the invoice stays unsigned.
- **Rooms.** Each room is released and set **Available** and **Dirty**. A housekeeping checkout task is created when [Housekeeping Settings](../reference/housekeeping-settings.md) allow it. Active key cards of the stay are invalidated with the reason Checkout.
- **Guest history.** The guest's total stays, nights and spend are refreshed.
- **Status.** The reservation becomes **Checked Out**.

## Verify

- The reservation shows **Checked Out**, balance 0, and all invoices **Paid** or submitted.
- The room is **Dirty** on the Rooms page and has a pending task on the [Housekeeping](housekeeping.md) board.
- With KRA signing, the invoice carries the KRA receipt details.
- For an excess advance, a pending request is on **Refund Approvals**.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Invoice <n> must be submitted before checkout (only corporate invoices can remain draft)` | Click **Submit invoice**, or change the guest type to Corporate if the stay is billed to a company. |
| `Invoice <n> has outstanding amount of <amount>. Please process payment before checkout.` | Record the payment for the balance. |
| `Only checked-in guests can be checked out` | The reservation is not in house. |
| `An active front desk shift is required to check out guests. Please open a shift first.` | Open a shift. |
| **Check out** is disabled with "Choose room condition and keys returned" | Fill both fields in **Room and key**. |
| No **Merge** button | The drafts belong to different customers; merge only works for one customer's drafts. |
| KRA signing did not happen | The service could not be reached; the stay is still closed. See [Troubleshooting](../administration/troubleshooting.md) to restore the connection. |

See [Error messages](../administration/error-messages.md) for the full list.
