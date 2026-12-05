---
title: Permits and compliance
order: 110
---

A [Dairy Permit](../reference/dairy-permit.md) records a licence or permit held by a farm site or collection center (KDB, public health, NEMA, transport or other) with its dates. The status is worked out from the expiry date, and a daily job reminds your compliance officers.

## Prerequisites

- A [Farm Site](sites-centers-and-routes.md) or [Collection Center](sites-centers-and-routes.md) the permit belongs to.
- Users with the Dairy Compliance Officer role to receive reminders.

## 1. Record a permit

Open `/desk/dairy-permit` and choose **Add Dairy Permit**.

![Dairy Permit list](../images/dairy-permit-01-list.png)

1. Choose the **Permit Type**, enter the **Permit No** (unique) and the **Company**.
2. Link the **Farm Site** or the **Collection Center**. One of the two is required.
3. Enter the **Issue Date**, **Expiry Date** and **Issuing Authority**, and attach the document.
4. Save.

![Dairy Permit form showing the expiring banner](../images/dairy-permit-02-form.png)

## 2. How the status is set

On every save:

| Condition | Status |
|---|---|
| Status is Suspended | Stays Suspended |
| No expiry date, no issue date | Draft |
| No expiry date, with an issue date | Active |
| Expiry date before today | Expired |
| Expiry date within the next 30 days | Expiring Soon |
| Otherwise | Active |

The form shows the banner "This permit is expiring within 30 days." for Expiring Soon permits. To suspend a permit, set its status to Suspended by hand.

## 3. Daily job

The daily job `check_permit_expiry` sets Active and Expiring Soon permits whose expiry date has passed to **Expired**. It also marks Active permits that have not yet expired as **Expiring Soon** and creates a ToDo with the text "<permit type> (<permit no>) expires in N days on <expiry date>" for each user holding the Dairy Compliance Officer role. See [Scheduled jobs](../administration/scheduled-jobs.md).

## Renewals

**Renewal Cost**, **Renewal Notes** and **Renewed Permit** let you record the renewal against the old permit. **Renewal Alert Days** is a stored value; the daily job uses its own fixed day marks.

## Common errors

| Message | Fix |
|---|---|
| A Dairy Permit must be linked to either a Farm Site or a Collection Center. | Fill one of the two links. |
| Expiry Date cannot be earlier than Issue Date. | Correct the dates. |
