---
title: Trip lifecycle
order: 10
---

A trip goes from a draft plan to a completed journey with fuel issued, expenses recorded and a Journal Entry posted. This page follows one trip through every step: plan it, submit it, issue fuel, start it, add expenses, complete it, check the accounting and, when needed, cancel it.

The screenshots come from a small demo fleet. They show three trips on the same route (`RT-2026-0004`, 160 km, 55 L standard fuel): `TRIP-2026-0033` for the planning and cancel screens, `TRIP-2026-0032` for the fuel, start, expense and completion screens, and `TRIP-2026-0031` for the cancelled completed trip. The steps are identical for every trip.

## Before you start

- A [Vehicle](../reference/custom-fields.md#vehicle-fields) with type Truck (and, optionally, a Vehicle of type Trailer).
- An Active [Driver](../reference/driver.md). Link the driver to an Employee if you want a Vehicle Log to be created.
- A [Route](../reference/route.md) with distance, standard fuel and the fixed expenses you want on every trip.
- [Trip Expense Types](../reference/trip-expense-type.md) with an **Expense Account**, for every expense you will record.
- For fuel from your own tank, a Fuel Pump with a stock warehouse (see [Fuel Pump](../reference/fuel-pump.md)).
- On the Company, a **Default Cash Account**, or the **Payable Account** you will set on each trip.

## 1. Plan the trip

1. Open **Fleet Management > Trip** and click **Add Trip** (or go to `/desk/trip/new`).
2. Choose the **Vehicle**, and a **Trailer** if the truck pulls one. The plate fields fill in.
3. Choose the **Driver** and, optionally, the **Route**. Add a **Purpose**.
4. Set **Planned Start** (and **Planned End**). Check that **Company** and **Cost Center** are right.

![New Trip form with vehicle, trailer, driver and route chosen](../images/trip-lifecycle-01-new-trip.png)

5. Press Ctrl+S (or click **Save**). The trip is saved as a **Draft**.

![Draft trip saved, with the route's mandatory toll added to the Expenses table](../images/trip-lifecycle-02-draft-saved.png)

Saving a new trip does three things for you:

- Origin, destination, planned distance and fuel allocated are copied from the route.
- Every route expense flagged **Auto-add to Trip** is added to **Expenses** with the description `Standard route expense` (the 1,500 toll in the screenshot).
- The totals are calculated.

Choosing the vehicle on the form also fills the default trailer of a truck, the vehicle's primary driver (when the driver is empty) and **Start Odometer** from the vehicle's Last Odometer. Change any of them before you save.

## 2. Submit the trip

Click **Submit**, then **Yes**. The status becomes **Planned**, the vehicle and trailer change to On Trip availability, and a draft Vehicle Log is created when Start Odometer is filled and the driver has an Employee.

![Planned trip with the Actions and Fuel menus](../images/trip-lifecycle-03-planned.png)

## 3. Issue fuel

You can issue fuel on a Draft, Planned or In Progress trip.

1. Open the **Fuel** menu and click **Issue Fuel**.
2. Choose **Source Type**: **Internal Tank** (fuel from your own pump) or **External Station** (fuel bought on the road).
3. For an internal tank, choose the **Fuel Pump** and enter the **Quantity (L)**. The fuel item comes from the pump. For an external station, enter the **Station Name**, **Receipt No**, **Fuel Item**, **Rate per Liter** and the **Quantity (L)**.
4. Click **Issue Fuel**.

![Issue Fuel dialog for an internal tank](../images/trip-lifecycle-04-issue-fuel-dialog.png)

The system creates and submits a [Fuel Entry](../reference/fuel-entry.md) for the trip. For an internal tank this also posts a stock issue from the pump's warehouse. The trip then shows the entry in **Fuel Entries**, **Total Fuel Issued**, **Fuel Cost** and **Total Cost**.

![Trip with the issued fuel entry, fuel cost and total cost](../images/trip-lifecycle-05-fuel-issued.png)

The trip refuses an expense row of type `Fuel` while fuel entries are linked: `Trip already has linked Fuel Entries. Remove the 'Fuel' expense row to avoid double-counting fuel costs.`

## 4. Start the trip

1. Open the **Actions** menu.

![Actions menu on a planned trip](../images/trip-lifecycle-05b-actions-menu.png)

2. Click **Start Trip** and confirm with **Yes**.

![Confirmation before starting the trip](../images/trip-lifecycle-06-start-confirm.png)

The confirmation reads `Are you sure you want to start this trip? This will capture the current odometer and fuel level from telematics.` Afterwards the message `Trip has been started successfully. Vehicle status updated to "On Trip".` appears.

The status becomes **In Progress**. **Actual Start**, **Started By** and **Start Method** (Dispatcher) are filled on the **Trip Control** tab, and the vehicle is marked not available.

![In Progress trip](../images/trip-lifecycle-07-in-progress.png)

**Where the start odometer comes from.** If the vehicle has an active [Telematics Device](../reference/telematics-device.md) that reports an odometer, Start Trip uses the device's odometer, replacing whatever you typed, and also stores the device's fuel level and position. Without a device, it uses the **Start Odometer** you typed or, when that is empty, the vehicle's **Last Odometer**. Check the value on the form after starting; correct the odometer of the vehicle's device or the Vehicle record first if it is out of date.

## 5. Add expenses on the road

1. Open the **Expenses** menu and click **Add Expense**.
2. Choose the **Expense Type**, enter the **Amount**, a **Description** and the **Expense Date**.
3. Click **Add Expense**, then close the confirmation message `Expense added successfully`.

![Add Trip Expense dialog](../images/trip-lifecycle-08-add-expense-dialog.png)

The row is added to **Expenses** with your user in **Added By**, and **Total Expenses** is updated. The button is available while the trip is In Progress. You can also add rows to the Expenses table directly while the trip is a Draft.

## 6. Complete the trip

1. Open **Actions** and click **Complete Trip**.
2. When the vehicle has a telematics device, the dialog shows the line `Telematics Odometer: {x} km | Manual Record: {y} km` and pre-fills **End Odometer (km)** from the device. Type the real value to override it. Enter **Fuel Consumed (L)** and **Completion Notes**. The telematics fuel consumption is stored separately on the Telematics tab.
3. Click **Complete Trip**.

![Complete Trip dialog](../images/trip-lifecycle-09-complete-dialog.png)

The status becomes **Completed**. The example trip shows:

![Completed trip with distance, fuel efficiency, expenses and the Journal Entry](../images/trip-lifecycle-10-completed.png)

- **Actual Distance** 162 km (99,099 minus 98,937).
- **Fuel Efficiency** 3.03 km/L (162 divided by 53.5 L).
- **Journal Entry** `ACC-JV-2026-00026`, posted with today's date.
- **Total Expenses** 2,100: the toll and the meals expense.

**Total Cost** and **Cost Per KM** are calculated when the document is saved from the form. In this example Total Cost shows 11,938.52 (the 1,500 toll and 10,438.52 of fuel); the 600 meals expense added after the trip was submitted appears in Total Expenses and in the Journal Entry.

The other results of completion are listed on [Trip](../reference/trip.md#complete-trip-dialog): the vehicle and trailer become Available, the vehicle's Last Odometer is updated, the route's averages and the vehicle's cost statistics are refreshed, the driver's statistics are updated, and a post-trip [Truck and Trailer Inspection](../reference/truck-and-trailer-inspection.md) is created when an inspection template exists for the vehicle.

## 7. Check the accounting

Open the **Journal Entry** link on the trip. It debits one line per expense account and cost center and credits the trip's Payable Account or the company's cash account with the total.

![Journal Entry created for the trip: expense accounts debited, cash credited](../images/trip-lifecycle-15-journal-entry.png)

For the example the entry is `Trip Expenses for TRIP-2026-0032`: debit Trip Tolls 1,500, debit Travel Expenses 600, credit Cash 2,100, all on cost center `Main - C`. The **General Ledger** button shows the same postings.

![General Ledger for the Journal Entry](../images/trip-lifecycle-19-general-ledger.png)

Fuel taken from your own tank is not in this entry; its stock issue was posted when the Fuel Entry was submitted. Fuel bought at an external station is debited to the expense account of the Trip Expense Type named `Fuel`. When the expenses and external fuel are zero, no Journal Entry is created.

If the trip had a Vehicle Log, the draft log shows the trip, driver and start odometer. Submit it from the HRMS **Vehicle Log** list when you want to keep it.

![Draft Vehicle Log created from the trip](../images/trip-lifecycle-16-vehicle-log.png)

## Cancel a trip

You can cancel a submitted trip that is Planned, In Progress or Completed.

1. If the trip has submitted Fuel Entries, cancel them first. Open **Fleet Management > Fuel Management > Fuel Entry**, select the entries of the trip, open **Actions** and click **Cancel**.

![Fuel Entry list with the Cancel action](../images/trip-lifecycle-13-fuel-list-cancel.png)

   Cancelling the Fuel Entry also cancels its stock issue and removes the row from the trip's **Fuel Entries**. If you try to cancel the entry from its own form while the trip exists, the system shows this message, because the trip and the entry refer to each other:

![Message shown when a Fuel Entry is cancelled from its form while linked to a trip](../images/trip-lifecycle-13b-cancel-linked-error.png)

2. Open the trip and click **Cancel**, then **Yes**.

![Confirmation to cancel the trip](../images/trip-lifecycle-12-cancel-confirm.png)

The trip shows the **Cancelled** badge and an **Amend** button.

![Cancelled trip](../images/trip-lifecycle-14-cancelled.png)

What changes: the vehicle and trailer Availability returns to Available. What does not change:

- The **Status** field keeps its earlier value (In Progress in the screenshot), and the **Actions** and **Expenses** menus can still be visible. The document status, shown in the badge, is the one that counts.
- A Journal Entry created at completion stays submitted. Open it from the trip's **Journal Entry** field and click **Cancel** if the expenses did not happen.

![A cancelled completed trip: its Journal Entry link is still filled](../images/trip-lifecycle-17-cancelled-trip-completed.png)

![The Journal Entry of that trip is still submitted and can be cancelled from Accounting](../images/trip-lifecycle-18-journal-entry-after-cancel.png)

To correct a cancelled trip, click **Amend**. It creates a new Draft copy of the trip.

## What runs in the background

| Event | Automatic action |
|---|---|
| Save a new trip | Route details, route expenses, totals |
| Submit | Status Planned, vehicle and trailer On Trip, Vehicle Log |
| Fuel Entry submitted for the trip | Row added to Fuel Entries, fuel totals recalculated |
| Start Trip | Status In Progress, odometer, fuel level and position from the device, vehicle marked unavailable |
| Complete Trip | Distance, efficiency, fuel variance, Journal Entry, Fleet Alert on a Critical variance, post-trip inspection, route and vehicle statistics |
| Cancel | Vehicle and trailer Available |

## Verify

- The trip badge reads **Completed** and Actual Distance equals End Odometer minus Start Odometer.
- The **Journal Entry** link is filled and its total equals Total Expenses (plus external-station fuel, if any).
- **Fuel Issued** equals the sum of the Fuel Entries rows.
- On the Vehicle, **Last Odometer** equals the End Odometer and Availability is Available.

## Common errors

| Message | Cause and fix |
|---|---|
| `Driver {0} is not active (Status: {1})` | Choose another driver or set the driver Active. |
| `Origin and Destination cannot be the same location` | Change the origin or destination on the trip or the route. |
| `Planned End Date cannot be before Planned Start Date` | Correct the dates. |
| `Vehicle {0} is not a Trailer (Type: {1})` | Choose a vehicle whose type is Trailer. |
| `Trip must be submitted before starting` | Submit the trip first. |
| `Trip must be in Planned status to start` | The trip was already started or finished. |
| `Trip must be In Progress to complete` | Start the trip first. |
| `Cannot add expenses to trip with status: {0}` | Expenses can be added to In Progress or Completed trips. |
| `Cannot issue fuel for trip with status: {0}` | Issue fuel while the trip is Draft, Planned or In Progress. |
| `Fuel Pump is required for Internal Tank fueling` | Choose the pump in the dialog. |
| `Fuel Item is required for External Station fueling`, `Rate per Liter is required for External Station fueling` | Fill both fields for an external station. |
| `Row {0}: No expense account found for expense type '{1}'. Please set an expense account on the Trip Expense Type.` | Set the expense account on the [Trip Expense Type](../reference/trip-expense-type.md), then complete the trip again. |
| `No payable/cash account found. Please set 'Payable Account' on the Trip or 'Default Cash Account' on Company {0}.` | Fill Payable Account on the trip, or the company's Default Cash Account. |
| `Cannot delete or cancel because Trip {0} is linked with Fuel Entry {1}` | Cancel the Fuel Entry from the Fuel Entry list first. |

## See also

- [Trip](../reference/trip.md) for every field and validation
- [Trip breakdowns](trip-breakdowns.md) when a vehicle stops on the road
- [Routes and locations](routes-and-locations.md)
- [Fuel Entry](../reference/fuel-entry.md), [Trip Expense Type](../reference/trip-expense-type.md)
- [Trip to accounting](../developer/trip-to-accounting.md)
