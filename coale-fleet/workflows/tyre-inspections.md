---
title: Tyre inspections
order: 20
---

Inspect every tyre on a vehicle, record tread depth, pressure and damage, and let the system raise a corrective work order when a tyre needs attention.

## Prerequisites

- The vehicle has tyres fitted through [Tyre Movements](tyre-management.md).
- You know the vehicle's odometer reading and the inspector (an Employee).
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Start the inspection

Open **Tyre Management > Tyre Inspection** and choose **Add Tyre Inspection**. Pick the vehicle, the inspection type, the odometer reading and the inspector.

![New Tyre Inspection with vehicle, type, odometer and inspector](../images/tyre-inspections-01-new.png)

### 2. Load the tyres

Save the inspection, then choose **Actions > Fetch Vehicle Tyres**. A row is added for each tyre on the vehicle with its position and recommended pressure.

![Actions menu with Fetch Vehicle Tyres on a saved draft inspection](../images/tyre-inspections-02-actions-menu.png)

### 3. Enter the readings

For each tyre enter the tread depth and pressure, the condition, the wear pattern, any damage and the action required.

![Readings for six tyres, including a poor tyre marked Replace and a low-pressure tyre marked Inflate](../images/tyre-inspections-03-readings.png)

Save. **Overall Condition** and **Follow-up Required** are calculated. A tyre that is Condemned or marked Replace makes the inspection Fail.

### 4. Submit

Submit the inspection. The tyres' tread depth and condition are updated. If follow-up is required, a corrective [Fleet Work Order](../reference/fleet-work-order.md) is created and linked in **Fleet Work Order**.

![Submitted Tyre Inspection with the status Submitted and six tyre rows](../images/tyre-inspections-04-submitted.png)

## What happens in the background

- The work order has maintenance type Corrective, priority High after a Fail and Medium after a Warning, and is scheduled for today. The message `Fleet Work Order {0} created for tyre issues` confirms it.
- The vehicle's last odometer is raised when your reading is higher.
- A tyre not fitted to the vehicle is rejected.

## Verify

- Open the new work order from the inspection's **Fleet Work Order** link and check its problem description.
- Open the [Tyre](../reference/tyre.md) and check its current tread depth and condition.

## Common errors

| Message | What to do |
|---|---|
| `Please save the document first before fetching tyres` | Save the inspection, then use the button. |
| `Please select a vehicle first` | Choose the vehicle. |
| `No tyres found on vehicle {0}` | Fit tyres with a Tyre Movement first. |
| `Tyre {0} is not currently installed on vehicle {1}. It is on {2}` | Remove the row or correct the vehicle. |

## See also

- [Tyre Inspection](../reference/tyre-inspection.md)
- [Preventive maintenance](preventive-maintenance.md)
- [Tyre management](tyre-management.md)
