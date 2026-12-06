---
title: Daily Fuel Reconciliation
order: 130
---

A Daily Fuel Reconciliation compares how much fuel left a tank, by dip stick, with how much the pumps say they dispensed, and flags any difference.

![Submitted Daily Fuel Reconciliation with a Critical variance and its explanation](../images/daily-fuel-reconciliation-01-form.png)

- DocType: `Daily Fuel Reconciliation` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Title field: `tank_name`.
- Track changes: yes.
- Linked DocTypes: Warehouse, Company, [Tank Calibration Chart](tank-calibration-chart.md), User, [Daily Pump Reading](daily-fuel-reconciliation.md).

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes |  |  |  | Yes |

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Series used to name the record (DFR-.YYYY.-.MM.-.####). Options: `DFR-.YYYY.-.MM.-.####`. Default `DFR-.YYYY.-.MM.-.####`. |
| Reconciliation Date | `reconciliation_date` | Date | Yes | Day being reconciled. One reconciliation is allowed per tank per day. Default `Today`. Shown in list view. |
| Tank (Warehouse) | `warehouse` | Link | Yes | Fuel storage tank being reconciled. Links to Warehouse. Shown in list view. |
| Tank Name | `tank_name` | Data |  | Name of the tank, copied from the warehouse. Read-only. Fetched from `warehouse.warehouse_name`. |
| Company | `company` | Link | Yes | Company of the tank. Links to Company. |
| Status | `status` | Select |  | Draft until you submit. Submitting sets Reconciled when the variance is OK, or Flagged when it is Warning or Critical. Options: `Draft`, `Submitted`, `Reconciled`, `Flagged`. Default `Draft`. Read-only. Shown in list view. |
| Calibration Chart | `calibration_chart` | Link |  | Active Tank Calibration Chart for the tank, picked on save. Links to [Tank Calibration Chart](tank-calibration-chart.md). Read-only. |
| **Opening Readings** | | Section | | |
| Opening Dip Reading | `opening_dip_reading` | Float |  | Dip reading at the end of the previous reconciliation of the tank. Read-only. |
| Opening Volume (Liters) | `opening_volume_liters` | Float |  | Volume at the end of the previous reconciliation. It is 0 on the first reconciliation of a tank. Read-only. |
| Opening Stock Balance (Liters) | `opening_stock_balance` | Float |  | Stock ledger balance of the tank at the start, for comparison. Read-only. |
| **Closing Dip Reading** | | Section | | |
| Closing Dip Reading | `closing_dip_reading` | Float | Yes | Dip reading you take at the end of the day. |
| Closing Volume (Liters) | `closing_volume_liters` | Float |  | Volume for the closing dip, from the calibration chart. Read-only. |
| Measurement Time | `dip_measurement_time` | Time |  | Time the dip was taken. |
| Measured By | `measured_by` | Link |  | User who took the dip. Links to User. |
| Tank Drop (Liters) | `tank_drop_liters` | Float |  | Opening volume minus closing volume. Read-only. |
| **Pump Meter Readings** | | Section | | |
| Pump Readings | `pump_readings` | Table | Yes | One row per pump on the tank, with its previous and closing meter. Child table of [Daily Pump Reading](daily-fuel-reconciliation.md). |
| **Tank Deliveries** | | Section | | |
| Deliveries (Liters) | `deliveries_liters` | Float |  | Litres of submitted Tank Refill fuel entries into the tank on this date. Transfers are not counted. Read-only. |
| Delivery Entries | `delivery_entries_html` | HTML |  |  |
| **Reconciliation** | | Section | | |
| Total Pump Sales (Liters) | `total_pump_sales` | Float |  | Sum of litres dispensed by the pumps, excluding pumps that are Out of Service. Read-only. Shown in list view. |
| Expected Tank Drop (Liters) | `expected_tank_drop` | Float |  | Pump sales minus deliveries. Read-only. |
| Actual Tank Drop (Liters) | `actual_tank_drop` | Float |  | Opening volume minus closing volume. Read-only. |
| Variance (Liters) | `variance_liters` | Float |  | Actual drop minus expected drop. Read-only. Shown in list view. |
| Variance (%) | `variance_percent` | Percent |  | Absolute variance divided by expected drop, as a percentage. 0 when the expected drop is 0. Read-only. |
| Variance Status | `variance_status` | Select |  | OK, Warning or Critical, from the variance percent and the tank's threshold. Options: (blank), `OK`, `Warning`, `Critical`. Read-only. Shown in list view. |
| **Thresholds & Stock** | | Section | | |
| Threshold (%) | `threshold_percent` | Float |  | Threshold used: the warehouse's Variance Threshold Override, otherwise the Fleet Settings default. Read-only. |
| Closing Stock Balance (Liters) | `closing_stock_balance` | Float |  | Stock ledger balance of the tank at the end. Read-only. |
| Book vs Physical Variance (Liters) | `book_vs_physical_variance` | Float |  | Closing volume minus the stock ledger balance. Read-only. |
| **Notes & Actions** | | Section | | |
| Variance Explanation | `variance_explanation` | Small Text |  | Why the variance happened. Required on submit when the variance is Warning or Critical and Fleet Settings requires explanations. |
| Corrective Action | `corrective_action` | Small Text |  | What you did or will do about it. |
| Amended From | `amended_from` | Link |  | Original record when this one was created by Amend. Links to [Daily Fuel Reconciliation](daily-fuel-reconciliation.md). Read-only. |

### Child table: Daily Pump Reading

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Fuel Pump | `fuel_pump` | Link | Yes | Pump being read. Links to [Fuel Pump](fuel-pump.md). Shown in list view. |
| Pump Name | `pump_name` | Data |  | Pump name, copied from the pump. Read-only. Fetched from `fuel_pump.pump_name`. |
| Status | `pump_status` | Select |  | Pump status at the time. Out of Service pumps are left out of the pump sales. Options: `Active`, `Maintenance`, `Out of Service`. Default `Active`. |
| Previous Meter Reading | `previous_meter_reading` | Float |  | Meter at the end of the previous reading. Filled from the pump when you load pumps or save. Read-only. Shown in list view. |
| Closing Meter Reading | `closing_meter_reading` | Float | Yes | Meter at the end of the day. It must not be lower than the previous reading. Shown in list view. |
| Liters Dispensed | `liters_dispensed` | Float |  | Closing minus previous meter reading. Read-only. Shown in list view. |
| Reading Time | `reading_time` | Time |  | Time the meter was read. |
| Notes | `notes` | Data |  | Free text. |

## How the figures are worked out

| Figure | Formula |
|---|---|
| Deliveries | Litres of submitted Tank Refill [Fuel Entries](fuel-entry.md) into the tank on the date |
| Total Pump Sales | Sum of litres dispensed by the pump rows, leaving out pumps that are Out of Service |
| Expected Tank Drop | Total Pump Sales minus Deliveries |
| Actual Tank Drop | Opening volume minus closing volume |
| Variance (L) | Actual drop minus expected drop |
| Variance (%) | Absolute variance divided by expected drop, times 100; 0 when the expected drop is 0 |
| Book vs Physical | Closing volume minus the stock ledger balance of the tank |

**Variance Status** uses the tank's **Variance Threshold Override** (on the Warehouse) or, when that is empty, the Default Variance Threshold in [Fleet Settings](../getting-started/fleet-settings.md). It is OK when the percentage is at or below the threshold, Warning when it is at or below the Critical Threshold, and Critical above that.

Only Tank Refill entries count as deliveries. Fuel moved in or out by a Transfer is not a delivery, so it shows up as variance.

## What happens when you save

- **One per tank per day.** `A reconciliation already exists for Demo Depot Diesel Tank - C on 2026-12-05`.
- **Chart.** The tank's Active [Tank Calibration Chart](tank-calibration-chart.md) is picked. Without one: `No active calibration chart found for warehouse {0}. Please create one first.`
- **Opening.** Opening dip and volume come from the tank's previous reconciliation. The first one for a tank opens at 0.
- **Closing.** The closing volume comes from the closing dip and the chart. The form calls the chart as soon as you enter the dip.
- **Meters.** Each pump row gets its previous reading from the pump. A closing meter below the previous one is refused: `Closing meter reading for pump Demo Pump 1 cannot be less than previous reading`.
- **Figures.** Deliveries, pump sales, expected and actual drop, variance, status, threshold and the stock balances are filled in.

The form recalculates some of these figures as you type, before the first save, so they can differ from the saved numbers. The saved values are the correct ones.

![A new reconciliation with the tank and date chosen and the Load Pumps button](../images/daily-fuel-reconciliation-10-new-load-pumps.png)

**Load Pumps** (draft only) replaces the pump rows with the tank's pumps that are not Inactive and fetches their previous meters. With none you see `No active pumps found for this warehouse`.

> **Unverified:** The over-capacity check `Closing volume {0} L cannot exceed tank capacity {1} L` could not be triggered on the test site, so the exact case in which it appears is not confirmed.

## What happens when you submit

- **Explanation.** When the status is Warning or Critical and Fleet Settings requires explanations, a Variance Explanation is needed: `Variance Explanation is required when variance status is Critical`.
- **Status.** The document status becomes **Reconciled** for OK, or **Flagged** otherwise.
- **Pumps.** Each pump's Current Meter Reading, Last Meter Reading Date and Last Closing Meter are updated.
- **Tank.** The warehouse's Last Reconciliation Date is updated.

![Reconciliation list with status and variance](../images/daily-fuel-reconciliation-02-list.png)

## Server methods

`get_pumps_for_tank` returns the tank's pumps. `get_previous_reconciliation` returns the closing dip and volume of the last reconciliation before a date.

## See also

- [Daily fuel reconciliation workflow](../workflows/daily-fuel-reconciliation.md)
- [Fuel Reconciliation Summary](../reports/fuel-reconciliation-summary.md)
- [Fuel Pump](fuel-pump.md), [Tank Calibration Chart](tank-calibration-chart.md), [Fuel Entry](fuel-entry.md)
