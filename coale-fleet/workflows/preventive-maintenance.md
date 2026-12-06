---
title: Preventive maintenance
order: 40
---

Plan a service for a vehicle, issue the parts from stock, record the work, and let the vehicle's next service date and odometer follow from the completed job.

## Prerequisites

- The vehicle exists, ideally with a service schedule: **Next Service Due** and **Next Service (Km)** in the Vehicle's Maintenance Schedule section.
- Parts are Items with stock in a warehouse, for example the `Demo Parts Store - C` warehouse used in the screenshots.
- A technician (Employee) and, for outside work, a Supplier.
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Create the work order

Open **Fleet Maintenance > Fleet Work Order** and add a new one. Choose the vehicle, maintenance type **Preventive**, priority and the scheduled date, then describe the job.

![Work order header: company, vehicle, maintenance type, status and schedule](../images/preventive-maintenance-01-new-a.png)

### 2. Add the parts and costs

Choose the service location (Internal Workshop or External Garage) and the technician. Add the parts in **Parts Used**: the rate is filled from stock valuation and the amount is quantity times rate. Add labour or garage charges as cost rows if you want them posted as expenses.

![Problem description, technician, parts used and cost rows](../images/preventive-maintenance-01-new-b.png)

![Completion section where Work Done is recorded](../images/preventive-maintenance-01-new-c.png)

### 3. Submit

Save, then submit. The status becomes **Pending**, the parts are issued with a Stock Entry and the vehicle is marked In Maintenance.

![Submitted work order with status Pending](../images/preventive-maintenance-02-pending.png)

![Parts used and cost summary of the submitted work order](../images/preventive-maintenance-05-parts-and-costs-a.png)

![Parts cost, service cost and total cost](../images/preventive-maintenance-05-parts-and-costs-b.png)

### 4. Start the work

Open the work order in the Coale Fleet web app (`/coale-fleet/work-orders/<name>`) and choose **Start Work**. The status becomes **In Progress** and **Started On** is recorded.

![Pending work order in the web app with the Start Work button](../images/preventive-maintenance-06-spa-start-work.png)

![A work order in progress as shown in the Desk, with its start time](../images/preventive-maintenance-03-in-progress.png)

### 5. Complete the work

Choose **Complete Work** in the web app and enter a description of the work done. The status becomes **Completed**.

![In Progress work order in the web app with the Complete Work button](../images/preventive-maintenance-07-spa-complete-work.png)

![Completed work order with start and completion times](../images/preventive-maintenance-04-completed.png)

![Completed work order as shown in the web app](../images/preventive-maintenance-08-spa-completed.png)

### 6. Set the next service

Update the vehicle's **Next Service Due** and **Next Service (Km)** in the **Maintenance Schedule** section for the next interval.

![Maintenance Schedule section of the Vehicle with next service due, next service odometer and last service date](../images/preventive-maintenance-09-vehicle-maintenance-schedule.png)

## What happens in the background

- Completing the work order sets the vehicle Available, **Last Service Date** to the completion date, and **Last Odometer** to the work order's odometer reading when one is entered.
- The daily job `check_maintenance_due` sends a notification to every Fleet Manager for vehicles whose next service date falls within **Maintenance Due Reminder Days** (default 7) and for vehicles within 500 km of their next service odometer. See [Fleet alerts](fleet-alerts.md).
- An Asset Maintenance Log is created when the work order has an **Asset Maintenance** and the vehicle is linked to an Asset.
- Cancelling a submitted work order cancels the Stock Entry and Journal Entry and sets the vehicle Available.

> **Unverified:** Work orders with cost rows were not submitted on the verification site, so the Journal Entry for labour and garage costs is not shown. Work orders with parts only were submitted, started and completed. Calculating the next service date and odometer automatically from service intervals was not observed; enter them on the vehicle.

## Verify

- The Stock Entry in **Linked Transactions** issued the parts and the stock balance fell.
- The vehicle is Available again and **Last Service Date** is today.
- **Total Cost** equals parts cost plus service cost.

## Common errors

| Message | What to do |
|---|---|
| `Work Order must be submitted before starting` | Submit the work order first. |
| `Work Order must be In Progress to complete` | Start the work first. |
| `Work Order must be started using the Start Work button before completing` | Use Start Work so that **Started On** is recorded. |
| `Scheduled date {0} is in the past` | Informational: choose a current date if the job is still planned. |
| `Vehicle {0} is not linked to an Asset. Link an Asset for full maintenance tracking.` | Informational: link an Asset to create Asset Maintenance Logs. |

## See also

- [Fleet Work Order](../reference/fleet-work-order.md)
- [Tyre inspections](tyre-inspections.md) and [Truck and trailer inspections](truck-and-trailer-inspections.md)
- [Fleet alerts](fleet-alerts.md)
