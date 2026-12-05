---
title: Front desk shifts and handover
order: 330
---

A front desk shift is a cash session. You open it with the cash and payment balances in the drawer, take payments during the day, then close it by counting what is in the drawer. At close you leave [Shift Handover Notes](../reference/shift-handover-note.md) for the next agent, who must read and acknowledge them before opening the next shift.

**Goal:** account for every payment mode at the end of each shift, flag differences, and pass open matters to the next shift.

**Who can do it:** an agent with a POS Profile allowed for their user opens and closes their own shift. Hotel Reception and Hotel Manager can write handover notes in Desk; Hotel Manager has full access. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- A POS Profile must exist for the front desk and your user must be allowed to use it.
- Close any shift left open on that profile. Opening a second one is refused with `POS Opening Entry already exists for profile {profile}`.
- Restaurant Settings holds the maximum cash variance percentage (default 5) used when a shift is closed.

## Steps

### 1. See the shifts

Open **Front Desk > Shifts** (`/Hotel/shifts`), headed **Front Desk Shifts**. The cards show Today's Shifts, Active Staff, Pending Notes and Variance Flagged. The controls are a **Status** filter, **Clear**, **Open Shift** (when you have no active shift) or **Close Shift** (when you have one), **Review Notes** and **Refresh**.

While a shift is active the **Current Shift Summary** card shows Check-ins, Check-outs, New Reservations and Revenue Collected for it. **Shift History** lists Shift ID, Staff, Start Time, End Time, Status, Variance and the actions **View** and **Report**.

![Front Desk Shifts page with the shift overview, current shift summary and history](../images/front-desk-shifts-and-handover-01-shifts-list.png)

### 2. Review the handover notes

When notes from earlier shifts are not acknowledged, a banner says "You have {n} unacknowledged handover notes from previous shifts". Click **Review Notes**. The dialog reads "Please review and acknowledge the following notes from previous shifts:" and lists each note with its category, priority, the shift it came from and the text. Click **Acknowledge** on each note, or **Acknowledge All**; the counter shows "{n} of {m} acknowledged". Click **Done**.

![Pending Handover Notes dialog](../images/front-desk-shifts-and-handover-03-review-notes.png)

### 3. Open a shift

1. Click **Open Shift**. The left side shows the **Previous Shift Summary**.
2. Choose the **POS Profile** (required). **Company** is filled in. **Shift Supervisor** is optional.
3. In the table of Payment Mode, Account Balance and **Opening Amount**, enter the amount in the drawer for each payment mode. **Total Opening** is added up.
4. Tick **I acknowledge receipt of the shift handover** (required only when a previous shift exists) and **I confirm the opening balance is correct**.
5. Click the open button.

> **Unverified:** the Open Shift form is not shown in a screenshot here because the documentation user already has an open shift on the sample site; the steps above are taken from the form's definition.

### 4. Close the shift

1. Click **Close Shift**. The dialog shows the **Current Shift Summary** (check-ins, unpaid and partially paid stays, check-outs, collections) and the lists **Check-ins During Shift**, **Checkouts During Shift** and **Collections by Payment Mode**.
2. In **Closing Balances by Payment Mode** you see, per payment mode, **Opening**, **Payments**, **Expected**, **Closing** and **Variance**. Enter the counted amount in **Closing** for each mode. The variance is the closing amount less the expected amount.
3. When the variance is more than 2% an amber warning reads "Significant variance detected ({n}%). This will be flagged for review."
4. Under **Handover Notes** click **Add Note** for each matter to pass on. Choose a **Category** (Important, Pending Task, Guest Request, Maintenance, VIP Alert, Payment Issue, Other) and a **Priority** (Low, Medium, High, Urgent), write the description, and optionally link a **Related Reservation** and **Related Room**.
5. Tick **I confirm all closing amounts are correct**. The page warns that once closed the shift cannot be modified.
6. Click **Close Shift**.

![Close Shift dialog with reconciliation table and handover notes](../images/front-desk-shifts-and-handover-02-close-shift-form.png)

### 5. Read the shift detail and report

Click **View** on a shift (`/Hotel/shifts/<shift id>`) to see the **Shift Information** (profile, start, end, duration), the **Summary** (check-ins, check-outs, reservations, revenue), the **Payment Modes** and the tables **Opening Balance**, **Check-ins** and **Check-outs**. Click **Back to Shifts** to return. **Report** in the history table opens the shift report, which can also be downloaded as a PDF.

![Shift detail for a closed shift](../images/front-desk-shifts-and-handover-04-shift-detail.png)

### 6. Handover notes in Desk

Notes are also listed at `/desk/shift-handover-note` with the closing entry, category, priority and acknowledged tick. Ticking **Acknowledged** in Desk records the time and the user.

## What the system does

- **Open:** the opening entry is a POS Opening Entry marked as a front desk shift. Payment modes of the profile that you leave out are added at 0, and the total opening amount is stored.
- **Close:** a POS Closing Entry is created and submitted for the shift, and one Shift Handover Note is created for each note you added. The closing time and session duration are stored on the opening entry.
- **Variance:** a cash variance above the maximum in Restaurant Settings stops the close: `Cash variance of {n}% exceeds the maximum allowed variance of {max}%. Please verify the cash count.`
- **Cancelling an opening entry** is refused once the session has sales: `Cannot cancel opening entry. Sales transactions exist for this session.`
- The [Daily operations report](daily-operations-report.md) lists each day's front desk shifts and notes.

## Verify

- The shift appears in **Shift History** with status **Closed** and a variance of OK or the flagged amount.
- The handover notes appear under **Review Notes** for the next agent and in Desk until acknowledged.
- **Pending Notes** on the Shifts page falls to 0 after all are acknowledged.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `User {user} does not have permission to use POS Profile {profile}` | Ask a manager to add your user to the profile. |
| `POS Opening Entry already exists for profile {profile}` | Close the open shift on that profile. |
| `Previous POS session is still open. Please close it first.` | Close the earlier session. |
| `Opening balances are required` | Enter the opening amounts. |
| `POS Closing Entry {name} already exists for this shift.` | The shift is already closed. |
| `Cash variance of {n}% exceeds the maximum allowed variance of {max}%. Please verify the cash count.` | Recount the drawer and correct the closing amount. |
| `Closing ID is required` / `POS Closing Entry {name} not found` | Open the report from a closed shift in the history table. |

See also [Shift Handover Note](../reference/shift-handover-note.md) and [Daily operations report](daily-operations-report.md).
