---
title: Fleet costs
order: 130
---

Set up overhead cost centers and expenses, generate a Vehicle Cost Summary for a vehicle and period, and read the cost trend.

## Prerequisites

- Vehicles with insurance, road tax, registration and depreciation values, and Trips or fuel entries in the period.
- Benchmark Cost per KM in [Fleet Settings](../getting-started/fleet-settings.md) if you want a rating against your own target.
- You hold the Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Create a cost center

Open [Fleet Cost Center](../reference/fleet-cost-center.md) from **Reports > Fleet Cost Center**, choose **Add Fleet Cost Center**, enter the name, type, Allocation Method, the rate and Allocation Based On, then save.

![New cost center with Per Day allocation](../images/fleet-costs-01-new-cost-center.png)

To preview the charge, open a saved cost center and choose **Actions > Test Allocation**.

![Actions menu on a cost center](../images/fleet-costs-02-actions-menu.png)

> **Unverified:** On the test site Test Allocation returned a server message instead of an amount. Use the examples on the [Fleet Cost Center](../reference/fleet-cost-center.md) page.

### 2. Record an expense

Open `/desk/fleet-expense` and add a [Fleet Expense](../reference/fleet-expense.md). A Direct expense needs a vehicle; a Distributed one is shared by all active vehicles.

![New Distributed expense](../images/fleet-costs-04-new-expense-distributed.png)

![Direct expense without a vehicle is refused](../images/fleet-costs-05-error-direct-needs-vehicle.png)

### 3. Generate a Vehicle Cost Summary

Open **Reports > Vehicle Cost Summary**, add a record, choose the vehicle and the period, and save. All costs are calculated on save.

![Saved Vehicle Cost Summary](../images/fleet-costs-07-new-summary-saved.png)

If the period end is before the start you see a message:

![Period error](../images/fleet-costs-06-error-period.png)

### 4. Recalculate and view trends

Choose **Actions > Recalculate Costs** after new trips, fuel or expenses are entered. **Actions > View Cost Trends** opens the [Cost Per KM Report](../reports/cost-per-km-report.md) for the vehicle and period.

![Actions menu of a Vehicle Cost Summary](../images/fleet-costs-08-summary-actions.png)

![Cost Per KM Report opened from View Cost Trends](../images/fleet-costs-09-cost-trends-report.png)

## Background behaviour

A scheduled job creates a summary for today for every vehicle that is not Inactive.

## How to verify

Compare the summary's total with the sum of its categories, and with the [Vehicle TCO](../reports/vehicle-tco.md) report for the same period.

## Common errors

| Message | What to do |
|---|---|
| `Vehicle is required when Allocation Method is Direct` | Choose a vehicle or use Distributed. |
| `Period Start cannot be after Period End` | Correct the dates. |
| `Cost Per KM is required for Per KM allocation` | Enter the rate. |

## See also

- [Vehicle Cost Summary](../reference/vehicle-cost-summary.md)
- [Vehicle TCO and cost per km](../reports/vehicle-tco-and-cost-per-km.md)
