---
title: Tyre management
order: 10
---

Register new tyres, fit them to a vehicle position, rotate and remove them, move them between warehouses and dispose of them, with the history, kilometres and cost per kilometre kept on the tyre.

## Prerequisites

- A [Vehicle Tyre Configuration](../reference/vehicle-tyre-configuration.md) is set on each vehicle (**Tyre Configuration**), so positions are checked. The positions come from [Tyre Position](../reference/tyre-position.md).
- For stock tracking: a serialised Item whose Serial No matches the tyre's serial number, and warehouses for the tyre store.
- You hold the Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Register the tyre

Open **Tyre Management > Tyre** and choose **Add Tyre**. Enter the serial number, brand, size and the purchase details (date, cost, supplier, warranty). Add the Item Code and warehouse if you track stock, then the initial and minimum tread depth and the expected life in kilometres.

![New Tyre form, identification, specifications and purchase information](../images/tyre-management-01-new-tyre-a.png)

![Performance tracking section with tread depths, expected life and retread limits](../images/tyre-management-01-new-tyre-b.png)

Save. The tyre is named `TYRE-<year>-<number>` and starts as New. The amortization rate is purchase cost divided by expected life.

### 2. Fit the tyre

Create a [Tyre Movement](../reference/tyre-movement.md) of type **Installation**. Choose the vehicle, enter the odometer reading and add a row for each tyre with its **To Position**. Enter the From Warehouse when stock is tracked.

![New Tyre Movement of type Installation with a tyre row for position FL](../images/tyre-management-02-new-installation.png)

Save and submit. Each tyre becomes In Service on that vehicle and position and gets a row in its installation history. A Material Issue Stock Entry is created when the warehouse and item are set.

### 3. Rotate tyres

Create a Tyre Movement of type **Rotation** on the same vehicle. For each tyre enter the new **To Position**; the current position is the **From Position**. Two tyres can swap in one movement.

![Submitted Rotation movement swapping two tyres between positions](../images/tyre-management-03-rotation.png)

### 4. Remove a tyre

Create a Tyre Movement of type **Removal** with the vehicle, the odometer reading and the tyre. Choose a reason, and a **To Warehouse** if the tyre goes back into stock. On submit the kilometres run since installation are added to the tyre's **Total Km Traveled** and the tyre becomes Spare.

![Submitted Removal movement](../images/tyre-movement-02-form-removal.png)

### 5. Move a tyre between warehouses

Create a movement of type **Transfer to Warehouse** with the From and To Warehouse and the tyre.

![Transfer to Warehouse movement from the tyre store to the retread bay](../images/tyre-management-04-transfer-warehouse.png)

### 6. Dispose of a tyre

Create a movement of type **Disposal**, choose the reason and add the tyre. On submit the tyre becomes Disposed.

![Disposal movement with the reason Damage](../images/tyre-management-05-disposal.png)

### 7. Review the tyre

Open the [Tyre](../reference/tyre.md). The top of the form shows the status, vehicle and position. The performance and cost sections show the current tread depth, kilometres, cost per kilometre, accumulated cost and remaining value; the **Installation History** section lists each stay on a vehicle.

![Tyre form for a tyre in service on a prime mover](../images/tyre-management-06-tyre-in-service-a.png)

![Performance tracking and cost amortization of the same tyre](../images/tyre-management-06-tyre-in-service-b.png)

## What happens in the background

- Submitting a movement writes the entered tread depth and condition to the tyre and raises the vehicle's last odometer when your reading is higher.
- The same Tyre Movement can carry several tyres; install a full axle in one document.
- A daily job notifies Fleet Managers about tyres at or near minimum tread, tyres due for rotation and tyres overdue at the retreader. See [Fleet alerts](fleet-alerts.md).
- Cancelling a movement reverses the changes and cancels its Stock Entry.

## Verify

- The tyre's status, **Current Vehicle** and **Current Position** match the movement.
- The vehicle's Tyre Management section lists the tyres in the right positions.
- The tyre list shows the expected counts by status.

## Common errors

| Message | What to do |
|---|---|
| `Tyre {0} is not available for installation. Current status: {1}` | Only New or Spare tyres can be fitted. Remove the tyre first. |
| `Tyre {0} is already installed on vehicle {1}` | Check the serial number. |
| `Invalid tyre position '{0}' for vehicle {1}. Valid positions: {2}` | Choose a position from the vehicle's tyre configuration. |
| `Vehicle is required for {0}` | Installation, Removal and Rotation need a vehicle. |
| `To Position is required for tyre {0} in {1}` | Fill in the new position of every row. |

The full list of checks is on the [Tyre Movement](../reference/tyre-movement.md) page.

## See also

- [Tyre](../reference/tyre.md), [Tyre Movement](../reference/tyre-movement.md)
- [Tyre inspections](tyre-inspections.md) and [Tyre retreading](tyre-retread.md)
