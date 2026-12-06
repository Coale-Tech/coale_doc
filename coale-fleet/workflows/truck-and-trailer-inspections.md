---
title: Truck and trailer inspections
order: 50
---

Check a truck or trailer against a checklist before a trip or at a set interval, and raise a corrective work order automatically when a point is marked Fail.

## Prerequisites

- A [Truck Inspections Template](../reference/truck-inspections-template.md) exists for each vehicle type you inspect. The templates named Truck and Trailer are loaded automatically.
- The vehicle has its Vehicle Type set to Truck or Trailer, and you know the driver and the odometer reading.
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Start the inspection and load the checklist

Open **Fleet Maintenance > Truck and Trailer Inspection** and add a new one. Choose the vehicle, the driver, the odometer reading and the inspection date. When you pick the vehicle the form selects the template for its type and loads the points.

![New inspection with vehicle, template, driver, odometer and date entered](../images/truck-and-trailer-inspections-01-new-a.png)

The message `{0} inspection points loaded` confirms the load. The Truck template has 67 points grouped by area, shown here from the first page of the table. Below the table the form still carries the older checklist tables, which new inspections leave empty; see [Truck inspection checklists](../reference/truck-inspection-checklists.md).

![Inspection checklist with the points loaded and no results yet](../images/truck-and-trailer-inspections-01-new-b.png)

### 2. Record the results

Set the **Result** of every point to Pass, Fail or N/A and add remarks for anything that needs attention. Tick **Is Critical** on the points that must be treated as urgent when marked Fail. Save the document.

![Saved draft inspection with results entered, ready to submit](../images/truck-and-trailer-inspections-02-draft.png)

The form counts the results and sets **Inspection Overall Result**: Incomplete while any point has no result, Fail when any point is marked Fail and Pass otherwise.

### 3. Submit and start

Submit the inspection. Choose **Start Inspection** to move it to **In Progress** while the check is carried out.

![Submitted inspection in progress with the Actions menu available](../images/truck-and-trailer-inspections-03-in-progress.png)

### 4. Complete the inspection

Choose **Actions > Complete Inspection**. The status becomes **Completed** and **Completed By** and **Completed On** are recorded.

![Completed inspection of a truck](../images/truck-and-trailer-inspections-04-completed-fail.png)

When the overall result is Fail, a corrective [Fleet Work Order](../reference/fleet-work-order.md) is created and linked in **Corrective Work Order**, with the message `Corrective Work Order {0} created for failed inspection items`.

![Inspection summary with overall result Fail, the pass, fail and N/A counts and the corrective work order link](../images/truck-and-trailer-inspections-04-completed-fail-summary.png)

### 5. Inspect a trailer

Trailers use the Trailer template, which has 30 points.

![Completed trailer inspection using the Trailer template](../images/truck-and-trailer-inspections-05-trailer-a.png)

![Trailer checklist points](../images/truck-and-trailer-inspections-05-trailer-b.png)

![Trailer inspection result and summary](../images/truck-and-trailer-inspections-05-trailer-c.png)

## What happens in the background

- The corrective work order is scheduled for the next day. Its priority is High when a point marked Fail is critical and Medium otherwise. **Source Inspection** and **Source Trip** are filled in.
- Completing a passed inspection creates no work order.

## Verify

- **Inspection Overall Result** is what you expect.
- For a Fail, open the work order from **Corrective Work Order** and check the problem description and priority.
- The work order follows the [preventive maintenance](preventive-maintenance.md) flow from here.

## Common errors

| Message | What to do |
|---|---|
| `Inspection must be submitted before starting` | Submit the inspection first. |
| `Inspection must be Submitted or In Progress to complete` | Submit it, then start or complete it. |
| `No default inspection template found for vehicle type {0}. Please select a template manually or create one.` | Choose a template, or create one for that vehicle type. |

## See also

- [Truck and Trailer Inspection](../reference/truck-and-trailer-inspection.md)
- [Truck Inspections Template](../reference/truck-inspections-template.md)
- [Preventive maintenance](preventive-maintenance.md)
