---
title: Vehicles and assets
order: 40
---

Set up your trucks and trailers once so trips, fuel and costs attach to the right vehicle. This page covers creating a truck and a trailer, pairing them with a default trailer, the fuel tank warehouse the system creates for each non-trailer vehicle, availability, and the link to an Asset record.

The Vehicle is the standard ERPNext Vehicle DocType with extra fleet fields, listed on [Custom fields](../reference/custom-fields.md#vehicle-fields).

## Before you start

- The parent fuel warehouse name (and, optionally, a custom company abbreviation) in [Fleet Settings](../getting-started/fleet-settings.md). The system creates the parent warehouse when it does not exist.
- For depreciation and valuation, an Asset for each vehicle (optional).

## 1. Create a trailer

1. Open **Fleet Management > Vehicle** and click **Add Vehicle** (or go to `/desk/vehicle/new`).
2. Enter **License Plate**, **Make** and **Model**, and set **Vehicle Type** to **Trailer**. Fill the other required fields, marked with a red asterisk.
3. Click **Save**.

![A trailer vehicle record](../images/vehicles-and-assets-02-trailer-form.png)

A trailer is not given a fuel tank warehouse.

## 2. Create a truck and assign its default trailer

1. Add a Vehicle with **Vehicle Type** set to **Truck** (the default).
2. Fill the plate, make and model, and the fleet details: **Fleet Type**, **Operating Region**, **Fleet Department**, **Primary Driver**.
3. Choose the trailer in **Default Trailer**. The **Trailer Plate** fills in.
4. Click **Save**.

![A truck vehicle record with its default trailer and availability](../images/vehicles-and-assets-01-vehicle-form.png)

| Message | Cause |
|---|---|
| `Only Trucks can have a default trailer assigned` | You chose a Default Trailer on a vehicle that is not a Truck. |
| `Default trailer must be a vehicle with type 'Trailer'. {0} is a {1}` | The chosen vehicle is a Truck, Bus or another type. |

When you choose this truck on a [Trip](../reference/trip.md), the form fills the default trailer for you.

## 3. The fuel tank warehouse

When you save a vehicle that is not a Trailer, the system creates a warehouse named `<vehicle> Fuel Tank - <company abbreviation>` of type Transit, under the parent fuel warehouse. It is filled in **Fuel Tank Warehouse** under **Fuel Stock Management**, and the message `Virtual fuel tank warehouse '{0}' created for vehicle {1}` appears.

![Fuel tank warehouse created for a vehicle](../images/vehicles-and-assets-03-fuel-tank-warehouse.png)

This warehouse is what a [Fuel Entry](../reference/fuel-entry.md) fills when fuel is issued to the vehicle. Set the vehicle's **Fuel Item** (Diesel, Petrol) in the same section.

![Vehicle sections: cost analytics and fuel stock management](../images/vehicles-and-assets-05-vehicle-sections.png)

## 4. Availability

Two fields tell you whether a vehicle can take a job: **Availability** (Available, On Trip, Reserved, In Maintenance, Unavailable) and the **Is Available** checkbox.

- Submitting a trip sets the truck and its trailer to **On Trip**. **Start Trip** and a breakdown clear **Is Available** on the truck.
- **Complete Trip** ticks **Is Available** again when the truck has no other trip In Progress or in Breakdown. **Cancel** sets Availability to Available for the truck and trailer, but does not change **Is Available**: after cancelling a trip that was In Progress, tick it again on the Vehicle if the vehicle should be offered to new trips.
- The Reassign Trip dialog on a [Trip Breakdown](../reference/trip-breakdown.md) only offers vehicles whose **Is Available** is ticked.
- **Current Trip**, **Current Trailer** and **Paired Truck** are read-only and show the pairing while a trip runs.

Use the vehicle list to see the fleet at a glance.

![Vehicle list](../images/vehicles-and-assets-04-vehicle-list.png)

## 5. Cost analytics

**Cost Analytics** shows **Total Trip Cost**, **Total Distance (KM)**, **Avg Cost Per KM**, **Total Maintenance Cost** and **Total Accident Cost**. Completing a trip refreshes the first three.

## 6. Link an Asset

Choose an Asset in **Linked Asset** to bring in its name, status, purchase amount and current value. The Vehicle and Asset records are kept in step by the system through document events.

> **Unverified:** The Asset and Vehicle synchronisation (the Asset's **Is Vehicle** and **Vehicle** fields, and the Vehicle's **Asset** field) was not exercised on the test site for this documentation. Check both records after you link them.

## Verify

- The truck shows a **Fuel Tank Warehouse**; the trailer does not.
- Choosing the truck on a new Trip fills the trailer.
- After completing a trip, **Total Trip Cost** and **Total Distance (KM)** on the vehicle have increased.

## See also

- [Custom fields](../reference/custom-fields.md#vehicle-fields)
- [Trip lifecycle](trip-lifecycle.md), [Trip](../reference/trip.md)
- [Telematics Device](../reference/telematics-device.md)
