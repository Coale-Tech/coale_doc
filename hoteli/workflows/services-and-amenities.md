---
title: Services and amenities
order: 80
---

Hoteli keeps two catalogues next to the rooms. **Hotel Services** are things guests can book and pay for, such as an airport transfer. **Hotel Amenities** describe what the hotel offers, such as free Wi-Fi or paid laundry pressing. Separately, you can post **additional charges** (laundry and other services) to a guest's room from the reservation. This page covers all three.

**Goal:** publish what the hotel offers, and bill extras to a stay.

**Who can do it:** the Hotel Manager role creates and edits services and amenities; front desk roles view them and post charges to stays.

## Before you start

- To post charges, the items must exist in ERPNext in the right item group: **Laundry** items appear on the Laundry tab, and items in the **Services** group appear on the Other Services tab. Items must be enabled and have a selling rate.
- The guest is checked in, so there is a stay to bill ([Check-in](check-in.md)).

## Steps

### 1. Manage services

1. Open the Hotel Services page at `/Hotel/services` in the Hotel web app.
2. Search by name, and filter by **Type** and **Status**.
3. Each card shows the name, type, status, description, base price, duration, booking requirement, maximum capacity, availability and inclusions.
4. Click **New Service** to add one. Fill the service name, type (Room Service, Concierge, Transportation, Spa & Wellness, Dining, Entertainment, Business or Other), base price, duration in minutes, maximum capacity, available hours, how many hours in advance it must be booked, requirements, inclusions, restrictions and features.

![Hotel Services page](../images/services-and-amenities-01-services-list.png)

### 2. Manage amenities

1. Open the Hotel Amenities page at `/Hotel/amenities`. Search by name and filter by **Type** (Room, Hotel, Dining, Recreation, Business or Other) and **Pricing** (free or paid).
2. Each card shows the name, whether it is free or paid, the type, description, price, availability hours and features.
3. Click **New Amenity** to add one. Tick **Is Free** for a free amenity; otherwise enter the **Charge Amount**.

![Hotel Amenities page](../images/services-and-amenities-02-amenities-list.png)

### 3. Post an additional charge to a stay

1. Open the in-house reservation and click **Add charge** on the **Folio** card (or **...** > **Add charge**).
2. In **Add Additional Charges**, pick the **Laundry** or **Other Services** tab and click **Add** next to each item. Set the quantity for each selected item.
3. Click **Add Charges**.

![Add Additional Charges dialog](../images/services-and-amenities-04-add-charge-dialog.png)

4. A message names the invoice that was created for the charges. The charge now appears under the room charge on the **Folio** card.

## What the system does

- Each charge becomes a row in the reservation's **Additional Charges** table with its quantity, rate, amount and date.
- A separate draft Sales Invoice is created for the new charges and linked to the reservation as a supplementary invoice. At check-out you can merge it into the primary invoice, so the guest receives one bill ([Check-out and folio invoicing](check-out-and-folio-invoicing.md)).
- The catalogue records are descriptive: saving a Hotel Service or Amenity does not post anything to a stay. Lists of features are stored as text for you.

See [Hotel Service](../reference/hotel-service.md) and [Hotel Amenity](../reference/hotel-amenity.md).

## Verify

- The new service or amenity shows as a card with the right price.
- After posting a charge, the **Folio** card shows the line and a higher total, and the invoice is listed under **Invoices**.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| "No laundry items configured" in the dialog | Create items in the **Laundry** item group in ERPNext. |
| "No service items configured" in the dialog | Create items in the **Services** item group. |
| `Failed to add charges` | The reservation could not be updated; reopen it and try again. |
| `Charges added but failed to create invoice: <reason>` | The charge row was saved. Fix the reason shown, then create the invoice again from **Add charge** or ask your administrator ([Troubleshooting](../administration/troubleshooting.md)). |
