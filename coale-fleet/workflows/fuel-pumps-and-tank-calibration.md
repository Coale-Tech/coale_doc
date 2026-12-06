---
title: Fuel pumps and tank calibration
order: 110
---

Set up a fuel tank, its pumps and its calibration chart so that fuel can be issued, dipped and reconciled.

## Prerequisites

- A Warehouse for each tank.
- The tank's dimensions, or a table of dip readings and volumes from a calibration.
- You hold the Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Mark the warehouse as a fuel tank

Open the Warehouse and expand **Fuel Storage Configuration**. Tick **Is Fuel Storage Tank**, choose the **Fuel Type**, and set **Tank Capacity** and **Minimum Level**. Tick **Is Fuel Pump** only if the warehouse itself is a pump. **Variance Threshold Override** sets a per-tank limit for [reconciliation](daily-fuel-reconciliation.md); 0 uses the Fleet Settings default. **Last Reconciliation Date** is filled in by reconciliations.

![Warehouse with Fuel Storage Configuration expanded](../images/fuel-pumps-and-tank-calibration-01-warehouse-fuel-settings.png)

### 2. Add the pumps

Open **Fuel Management > Fuel Pump** and choose **Add Fuel Pump**. Enter the pump name, the tank warehouse, the fuel item, the status and the starting **Current Meter Reading**, then save.

![New Fuel Pump form for Demo Pump 3](../images/fuel-pumps-and-tank-calibration-02-new-pump.png)

### 3. Create the calibration chart

Open **Fuel Management > Tank Calibration Chart** and choose **Add Tank Calibration Chart**. Enter the tank, set Status to Active and set Effective From. Then choose one of two methods:

- **Formula-Based:** choose the tank type and enter the dimensions. The capacity is calculated.
- **Measured:** add at least two rows of dip reading and volume.

![New formula-based chart for a vertical cylindrical tank](../images/fuel-pumps-and-tank-calibration-03-new-chart-formula.png)

Save. The chart shows the total capacity as an indicator.

### 4. Test the chart

On the saved, Active chart choose **Test Dip Calculation**, enter a dip reading and choose **Calculate**.

![Test dip dialog with a dip reading of 120](../images/fuel-pumps-and-tank-calibration-04-test-dip-dialog.png)

![Result message: dip reading 120 cm gives 23,294.03 liters](../images/fuel-pumps-and-tank-calibration-05-test-dip-result.png)

Compare the result with a known fill level before you rely on the chart.

## Background behaviour

- Reconciliation uses the Active chart with the latest Effective From. To replace a chart, create the new one and set the old one to Inactive.
- Reconciliation loads the pumps that are not Inactive for the tank.

## How to verify

Run the dip test at a few readings and check that volumes rise with the dip. Open [Daily Fuel Reconciliation](../reference/daily-fuel-reconciliation.md) for the tank and choose **Load Pumps** to see the pumps.

## Common errors

| Message | What to do |
|---|---|
| `At least 2 calibration points are required for measured calibration` | Add a second point. |
| `Duplicate dip readings are not allowed` | Remove the repeated dip. |
| `Volume must increase with dip reading. Check point at 20` | Correct the volume of the point named. |
| `Tank Diameter is required for cylindrical tanks` | Enter the diameter. |
| `No active calibration chart found for warehouse {0}` | Set a chart to Active. |

![Message for a measured chart with fewer than two points](../images/fuel-pumps-and-tank-calibration-06-chart-validation.png)

## See also

- [Fuel Pump](../reference/fuel-pump.md), [Tank Calibration Chart](../reference/tank-calibration-chart.md)
- [Daily fuel reconciliation](daily-fuel-reconciliation.md)
