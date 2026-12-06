---
title: Daily fuel reconciliation
order: 100
---

Move fuel through your tanks with issues, refills and transfers, then close each day by comparing the dip reading with the pump meters and explaining any variance.

## Prerequisites

- A Warehouse marked **Is Fuel Storage Tank**, with an Active [Tank Calibration Chart](../reference/tank-calibration-chart.md) and at least one [Fuel Pump](../reference/fuel-pump.md). See [Fuel pumps and tank calibration](fuel-pumps-and-tank-calibration.md).
- **Enable Daily Reconciliation** is on in [Fleet Settings](../getting-started/fleet-settings.md), with the variance thresholds and **Require Variance Explanation** set as you want them.
- You hold the Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## The fuel movements

Every movement is a [Fuel Entry](../reference/fuel-entry.md); each Internal Tank entry creates a Stock Entry when you submit it.

| Movement | Fuel Entry type | Stock Entry | Counted by the reconciliation |
|---|---|---|---|
| Fuel to a vehicle | Issue to Vehicle | Material Issue | Through the pump meter |
| Delivery to a tank | Tank Refill | Material Receipt | As a delivery |
| Tank to tank | Transfer | Material Transfer | Not counted, so it shows as variance |
| Balance correction | Adjustment | Material Issue | Not counted |

![Stock Entry created by an Issue to Vehicle fuel entry](../images/fuel-entries-10-stock-entry.png)

The steps to enter them are in [Fuel entries](fuel-entries.md). A delivery of 8,000 L into the Yard tank (`FUEL-2026-0028`) and a transfer of 1,000 L from the Yard tank to the Depot tank (`FUEL-2026-0029`) are the demo movements used below.

> **Unverified:** Adjustment is documented from the controller only; see [Fuel Entry](../reference/fuel-entry.md). The Transfer entry on the test site was created by script because the form had no destination field.

## Steps

### 1. Open a new reconciliation

Open **Fuel Management > Daily Fuel Reconciliation** and choose **Add Daily Fuel Reconciliation**. Choose the Tank (Warehouse) and the Reconciliation Date. The opening dip and volume are fetched from the previous reconciliation of that tank.

![New reconciliation form before the Load Pumps button appears](../images/daily-fuel-reconciliation-10-new-header.png)

The **Load Pumps** button appears once the form refreshes with a tank chosen. If it is not there, reload the form with the tank and date in the address, for example `/desk/daily-fuel-reconciliation/new?warehouse=<tank>&reconciliation_date=<date>`, or add the pump rows by hand; the previous meter readings are filled in on save.

![New reconciliation with the tank chosen and the Load Pumps button visible](../images/daily-fuel-reconciliation-10-new-load-pumps.png)

### 2. Enter the dip and the meters

Choose **Load Pumps**. Enter the **Closing Dip Reading**; the closing volume and calibration chart are filled in. Enter each pump's **Closing Meter Reading**.

![Reconciliation with pumps loaded and closing meter readings entered](../images/daily-fuel-reconciliation-11-pumps-loaded.png)

The form shows interim variance figures while you type. They are recalculated by the server on save.

### 3. Save and read the variance

Save. The deliveries for the date, the expected and actual tank drop, the variance, the status and the threshold are calculated. The demo record for the Depot tank on 2026-12-05 has pump sales of 55 L, an actual drop of -951.04 L and a variance of -1,006.04 L (1,829.16 percent), which is Critical.

![Saved draft showing a Critical variance and the prompt to submit](../images/daily-fuel-reconciliation-12-saved-draft.png)

### 4. Explain the variance and submit

Fill **Variance Explanation** and **Corrective Action**, then submit. The Depot variance is the 1,000 L transfer from the Yard tank, which the reconciliation does not treat as a delivery. Without an explanation, a Warning or Critical record shows `Variance Explanation is required when variance status is Critical`.

![Explanation required message on submit](../images/daily-fuel-reconciliation-13-error-explanation-required.png)

On submit the status becomes **Flagged** for Warning or Critical, or **Reconciled** for OK. Each pump's meter and the warehouse's Last Reconciliation Date are updated.

![Submitted reconciliation with status Flagged](../images/daily-fuel-reconciliation-14-submitted-flagged.png)

## Approval and thresholds

| Rule | Where it is set |
|---|---|
| Default variance threshold | Fleet Settings, **Default Variance Threshold Percent** (0.5 on the demo site) |
| Per-tank threshold | Warehouse, **Variance Threshold Override**; 0 uses the default |
| Critical threshold | Fleet Settings, **Critical Threshold Percent** (2.0 on the demo site) |
| Explanation required | Fleet Settings, **Require Variance Explanation** |

A variance at or below the threshold is OK, at or below the critical threshold is Warning, and above it is Critical. Submitting is the approval step; users with the Fleet Manager role can submit but not cancel.

## Background behaviour

- Only one reconciliation per tank per day is allowed.
- The next reconciliation opens with this one's closing dip and volume.
- Variance caused by a Transfer, a missing delivery or an uncorrected meter stays visible in the [Fuel Reconciliation Summary](../reports/fuel-reconciliation-summary.md).

## How to verify

Open the record and check that Variance Status and Status match the table above. Open the Stock Entries from the fuel entries to confirm quantities. Then run the Fuel Reconciliation Summary for the tank and date range.

## Common errors

| Message | What to do |
|---|---|
| `A reconciliation already exists for Demo Depot Diesel Tank - C on 2026-12-05` | Open the existing record, or choose another date. |
| `No active calibration chart found for warehouse {0}. Please create one first.` | Create or activate a [Tank Calibration Chart](../reference/tank-calibration-chart.md). |
| `Closing meter reading for pump {0} cannot be less than previous reading` | Re-read the pump meter. |
| `Variance Explanation is required when variance status is Critical` | Fill Variance Explanation. |
| `No active pumps found for this warehouse` | Add a [Fuel Pump](../reference/fuel-pump.md) to the tank. |

![Duplicate reconciliation message](../images/daily-fuel-reconciliation-15-error-duplicate.png)

## See also

- [Daily Fuel Reconciliation](../reference/daily-fuel-reconciliation.md)
- [Fuel Reconciliation Summary](../reports/fuel-reconciliation-summary.md)
