---
title: Fuel entries
order: 120
---

Record fuel issued to vehicles, delivered to tanks, moved between tanks or bought at an outside station, with the stock posted automatically.

## Prerequisites

- A fuel tank Warehouse with fuel in stock, set up as in [Fuel pumps and tank calibration](fuel-pumps-and-tank-calibration.md).
- A fuel Item, a [Vehicle](vehicles-and-assets.md) and, for an Issue, usually a [Fuel Pump](../reference/fuel-pump.md).
- You hold the Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Issue fuel to a vehicle

Open **Fuel Management > Fuel Entry** and choose **Add Fuel Entry**. Keep Entry Type **Issue to Vehicle** and Source Type **Internal Tank**. Choose the vehicle, the pump, the default source tank and the odometer reading. Add a row with the fuel item and litres; the rate defaults to the valuation rate.

![New Fuel Entry issuing 80 litres to a vehicle from a pump](../images/fuel-entries-01-new-issue.png)

Save and submit. A Stock Entry is created and the entry shows its name.

![Submitted Fuel Entry with its Stock Entry](../images/fuel-entries-02-issue-submitted.png)

![Material Issue Stock Entry created for the fuel entry](../images/fuel-entries-10-stock-entry.png)

### 2. Record a tank refill

Choose Entry Type **Tank Refill**. The **Tank Refill** section opens: choose **To Warehouse**, optionally the Supplier and Purchase Invoice, and add the row with litres and the purchase rate.

![New Tank Refill into the Yard tank, 5,000 litres](../images/fuel-entries-05-new-refill.png)

### 3. Transfer between tanks

Choose Entry Type **Transfer**, set the source tank on the row and the destination in To Warehouse.

![New Transfer entry form](../images/fuel-entries-12-new-transfer.png)

> **Unverified:** The Transfer form on the test site had no destination field, so the demo transfer (`FUEL-2026-0029`, 1,000 L from the Yard tank to the Depot tank) was created by script. Adjustment is documented from the controller only.

### 4. Record external fuel

Choose Source Type **External Station** and enter the station name and receipt number. No Stock Entry is created.

![Fuel Entry for an external station](../images/fuel-entries-11-external-station.png)

### 5. Cancel an entry

Use the list's Actions menu or the form's Cancel. The Stock Entry is cancelled with it. If a Trip still lists the entry, you must remove it from the Trip first.

![Cancel from the list Actions menu](../images/fuel-entries-03-list-actions-cancel.png)

![Message when a Trip is still linked to the Fuel Entry](../images/fuel-entries-04-cancel-linked-error.png)

## Background behaviour

- On submit an Issue links the vehicle's next Draft, Planned or In Progress Trip when none is chosen, and adds to the pump's Total Dispensed.
- The vehicle's Last Odometer is raised.
- A telematics difference of more than 5 L or 5 percent raises an alert.
- The fuel cost reaches the [Vehicle Cost Summary](../reference/vehicle-cost-summary.md) through the Trip or, if not linked, by posting date.

## How to verify

Open the Stock Entry and the **Stock Balance** of the tank, or open the list and check Status and Total Quantity.

## Common errors

| Message | What to do |
|---|---|
| `Insufficient fuel in Demo Depot Diesel Tank - C. Available: 38514.0L, Required: 99999L` | Lower the quantity or refill the tank first. |
| `Odometer reading 100 km cannot be less than the previous reading 99099 km` | Correct the odometer. |
| `Warehouse {0} is not configured as fuel storage. Enable 'Is Fuel Storage' in Warehouse settings.` | Tick Is Fuel Storage Tank on the warehouse. |
| `Cannot link fuel to Trip {0} with status Completed` | Choose an open Trip or leave the field empty. |
| `At least one fuel item is required` | Add a row. |

![Insufficient fuel message](../images/fuel-entries-07-error-insufficient-fuel.png)

![Odometer message](../images/fuel-entries-09-error-odometer.png)

## See also

- [Fuel Entry](../reference/fuel-entry.md)
- [Daily fuel reconciliation](daily-fuel-reconciliation.md)
