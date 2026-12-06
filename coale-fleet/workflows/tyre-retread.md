---
title: Tyre retreading
order: 30
---

Send a worn tyre to a retreader, track when it is due back, and put it back in stock with a longer life when the retread passes the quality check.

## Prerequisites

- The tyre is Spare or In Service and has not used all its retreads (**Max Retreads Allowed** on the [Tyre](../reference/tyre.md), default 2).
- A Supplier exists for the retreader.
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Remove the tyre from the vehicle

If the tyre is on a vehicle, submit a [Tyre Movement](../reference/tyre-movement.md) of type **Removal** first. This records the kilometres run and closes the installation history row.

### 2. Transfer the tyre to retread

Create a Tyre Movement of type **Transfer to Retread**, choose reason Retread, add the tyre and its measured tread depth, and submit. The tyre status becomes **Retreading**.

![Submitted Transfer to Retread movement for one tyre](../images/tyre-retread-10-transfer-to-retread.png)

### 3. Record the retread job

Open **Tyre Management > Tyre Retread** and add a new retread. Choose the tyre, the supplier, the retread type, the sent date, the expected return date and the cost. **Tread Depth Before** is filled in from the tyre.

![New Tyre Retread with the tyre, supplier, dates and cost entered](../images/tyre-retread-11-new.png)

Save and submit with status **Sent** (or **In Process** once the retreader starts). A submitted retread can no longer be edited.

![Submitted retread with status Sent, past its expected return date](../images/tyre-retread-12-sent-overdue.png)

### 4. Follow up overdue tyres

A retread is overdue when its status is Sent or In Process and its **Expected Return Date** has passed. The overdue list is available from the whitelisted method `get_overdue_retreads`, and a daily job notifies the responsible users. See [Fleet alerts](fleet-alerts.md).

![Tyre Retread list with the sent retread and a completed one](../images/tyre-retread-02-list.png)

### 5. Record the outcome

When the tyre returns, create the retread with the final result before you submit: status **Completed**, **Quality Check Passed** ticked, the **Actual Return Date**, **Tread Depth After**, the warranty and the final cost. Use status **Failed** if the retread did not pass.

![Completed retread submitted with quality check passed](../images/tyre-retread-13-completed.png)

> **Unverified:** Recording the outcome of a retread that was already submitted as Sent, by cancelling and amending it, was not run on the verification site. Fields are locked after submit, so the outcome is recorded when the retread is submitted.

### 6. Check the tyre

Open the tyre. After a passed retread it is Spare again, the **Retread Count** has increased by one, the tread depth is the new value and the retread cost is added to **Total Retread Cost**.

![Tyre after a completed retread, with retread count 1 and new tread depth](../images/tyre-retread-14-tyre-after-a.png)

![Cost amortization section showing the retread cost added](../images/tyre-retread-14-tyre-after-b.png)

## What happens in the background

| Outcome when submitted | Effect on the tyre |
|---|---|
| Completed, quality check passed | Retread count plus one, new tread depth, status Spare, condition Good |
| Failed | Status Scrap, condition Condemned |
| Sent or In Process | Stays Retreading |

Cancelling a retread reverses these changes. A completed retread goes back to Retreading with condition Fair; a retread with status Failed goes back to Retreading with condition Poor.

## Verify

- The tyre's status and **Retread Count** are as expected.
- The retread appears in the Tyre Retread list with the right status.
- The next installation of the tyre uses a normal Installation movement.

## Common errors

| Message | What to do |
|---|---|
| `Tyre {0} must be in 'Retreading' status. Current status: {1}. Use Tyre Movement to transfer the tyre to retread first.` | Submit a Transfer to Retread movement first. |
| `Tyre {0} has already been retreaded {1} times (max: {2}). Cannot retread again.` | The tyre has used its retreads; dispose of it. |
| `Tyre {0} cannot be sent for retread. Current status: {1}` | Only Spare or In Service tyres can be transferred. |

## See also

- [Tyre Retread](../reference/tyre-retread.md), [Tyre Movement](../reference/tyre-movement.md)
- [Tyre management](tyre-management.md)
