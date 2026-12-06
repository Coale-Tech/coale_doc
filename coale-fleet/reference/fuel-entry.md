---
title: Fuel Entry
order: 100
---

A Fuel Entry records fuel moving in or out of a tank, or fuel bought at an outside station, and posts the matching stock movement when you submit it.

![Fuel Entry of type Issue to Vehicle, showing the vehicle, source tank, fuel items and totals](../images/fuel-entry-01-form-issue.png)

- DocType: `Fuel Entry` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: Company, Vehicle, [Driver](driver.md), [Trip](trip.md), Warehouse, [Fuel Pump](fuel-pump.md), [Fuel Entry Item](fuel-entry.md), Item, Supplier, Purchase Invoice, Stock Entry.

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes | Yes |  |  | Yes |

## Entry types

| Entry Type | What it does | Stock Entry created on submit |
|---|---|---|
| Issue to Vehicle | Takes fuel from a tank into a vehicle. The vehicle is required on the form. | Material Issue, carrying the vehicle |
| Tank Refill | Brings a delivery into a tank. Shows the **Tank Refill** section with To Warehouse, Supplier and Purchase Invoice. | Material Receipt into To Warehouse |
| Transfer | Moves fuel from one tank to another. | Material Transfer from each row's Source Warehouse to To Warehouse |
| Adjustment | Corrects a tank balance. | Material Issue |

The Source Type decides whether stock is touched. **Internal Tank** uses your fuel tanks and creates a Stock Entry. **External Station** (station name and receipt number) only records the fuel and its cost; no Stock Entry is created.

![Fuel Entry of type Tank Refill with the Tank Refill and Stock Entry sections open](../images/fuel-entry-02-form-refill.png)

![Fuel Entry of type Transfer](../images/fuel-entry-03-form-transfer.png)

> **Unverified:** The **To Warehouse** field sits in the Tank Refill section, which the form shows only for Tank Refill. On the test site the Transfer form had no field for the destination tank, so the Transfer entries on the site were completed by script. A Transfer saved without To Warehouse stops on submit with `Target warehouse is mandatory for row 1`. Adjustment is documented from the controller; submitting an Adjustment on the test site stopped with `Source warehouse is mandatory for row 1`, so it was not verified end to end.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Series used to name the entry (FUEL-.YYYY.-.####). Options: `FUEL-.YYYY.-.####`. Default `FUEL-.YYYY.-.####`. |
| **Entry Details** | | Section | | |
| Entry Type | `entry_type` | Select | Yes | What the entry does to stock. Issue to Vehicle takes fuel out of a tank into a vehicle (Material Issue). Tank Refill brings fuel into a tank (Material Receipt). Transfer moves fuel between tanks (Material Transfer). Adjustment corrects the tank balance (Material Issue). Options: `Issue to Vehicle`, `Tank Refill`, `Transfer`, `Adjustment`. Shown in list view. |
| Date | `posting_date` | Date | Yes | Date of the fueling. Used as the posting date of the Stock Entry and as the date the Vehicle Cost Summary counts the fuel in. Default `Today`. Shown in list view. |
| Time | `posting_time` | Time |  | Time of the fueling. Used as the posting time of the Stock Entry. |
| Company | `company` | Link | Yes | Links to Company. |
| **Vehicle Issue** | | Section | | |
| Vehicle | `vehicle` | Link |  | Vehicle that received the fuel. Required for Issue to Vehicle by the form; the Stock Entry carries it only for Issue to Vehicle. Links to Vehicle. Required when `eval:doc.entry_type=='Issue to Vehicle'`. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | License plate of the vehicle, copied when you choose it. Read-only. Fetched from `vehicle.license_plate`. |
| Driver | `driver` | Link |  | Driver who fueled the vehicle. Links to [Driver](driver.md). |
| Driver Name | `driver_name` | Data |  | Name of the driver, copied when you choose the driver. Read-only. Fetched from `driver.full_name`. |
| Trip | `trip` | Link |  | Trip the fuel belongs to. When you leave it empty on an Issue, the vehicle's next Draft, Planned or In Progress Trip is linked on submit. A Trip in any other status is refused. Links to [Trip](trip.md). |
| Odometer (Km) | `odometer_reading` | Float |  | Odometer at fueling, in km. It must not be lower than the vehicle's last odometer. On submit it becomes the vehicle's Last Odometer. |
| Last Odometer | `last_odometer` | Float |  | The vehicle's last recorded odometer, shown for comparison. Read-only. |
| **Source** | | Section | | |
| Source Type | `source_type` | Select | Yes | Internal Tank draws from or adds to a fuel tank and creates a Stock Entry. External Station records fuel bought at a station and creates no Stock Entry. Options: `Internal Tank`, `External Station`. |
| Default Source Warehouse | `from_warehouse` | Link |  | Default source tank. Rows inherit it when their Source Warehouse is empty. Links to Warehouse. Shown when `eval:doc.source_type=='Internal Tank'`. |
| Fuel Pump | `fuel_pump` | Link |  | Pump that dispensed the fuel. On submit of an Issue its Total Dispensed grows by the entry quantity. Links to [Fuel Pump](fuel-pump.md). Shown when `eval:doc.source_type=='Internal Tank'`. |
| Station Name | `station_name` | Data |  | Name of the external station. Shown when `eval:doc.source_type=='External Station'`. |
| Receipt No | `receipt_no` | Data |  | Receipt number from the external station. Shown when `eval:doc.source_type=='External Station'`. |
| **Fuel Items** | | Section | | |
| Fuel Items | `items` | Table | Yes | One row per fuel item and quantity. At least one row is required. Child table of [Fuel Entry Item](fuel-entry.md). |
| **Totals** | | Section | | |
| Total Quantity (L) | `total_qty` | Float |  | Sum of the row quantities, in litres. Calculated on save. Read-only. Shown in list view. |
| Total Amount | `total_amount` | Currency |  | Sum of the row amounts. Calculated on save. Read-only. Shown in list view. |
| **Fuel (Deprecated)** | | Section | | |
| Fuel Item | `fuel_item` | Link |  | Hidden header copy of the first row's fuel item, filled on save. Links to Item. Hidden. |
| Fuel Type | `fuel_type` | Data |  | Hidden. Item group of the fuel item. Read-only. Hidden. Fetched from `fuel_item.item_group`. |
| Quantity (Liters) | `qty` | Float |  | Hidden header copy of the total quantity, filled on save. Hidden. |
| Rate per Liter | `rate` | Currency |  | Hidden header copy of the average rate (total amount divided by total quantity), filled on save. Hidden. |
| Total Amount | `amount` | Currency |  | Hidden header copy of the total amount, filled on save. Read-only. Hidden. |
| **Tank Refill** | | Section | | |
| To Warehouse (Tank) | `to_warehouse` | Link |  | Destination tank. Shown only for Tank Refill. Transfer needs it too and the Stock Entry is refused without it. Links to Warehouse. Required when `eval:doc.entry_type=='Tank Refill'`. |
| Supplier | `supplier` | Link |  | Supplier that delivered the fuel. Links to Supplier. |
| Purchase Invoice | `purchase_invoice` | Link |  | Purchase Invoice for the delivery. Reference only. Links to Purchase Invoice. |
| **Telematics Comparison** | | Section | | |
| Telematics Fuel Before (L) | `telematics_before` | Float |  | Fuel level reported by telematics before fueling, when available. Read-only. |
| Telematics Fuel After (L) | `telematics_after` | Float |  | Fuel level reported by telematics after fueling, when available. Read-only. |
| Variance (L) | `variance` | Float |  | Difference between the litres recorded and the litres the telematics saw. A realtime alert is raised when it exceeds 5 L or 5 percent. Read-only. |
| Ruptela Fuel Event ID | `ruptela_fuel_event_id` | Data |  | Reserved for a Ruptela fuel event. No process on this site fills it. Read-only. Unique. |
| **Stock Entry** | | Section | | |
| Stock Entry | `stock_entry` | Link |  | Stock Entry created on submit. Cleared when you cancel the entry. Links to Stock Entry. Read-only. |
| Receipt | `receipt_attachment` | Attach |  | Photo or scan of the receipt. |
| Amended From | `amended_from` | Link |  | Original entry when this one was created by Amend. Links to [Fuel Entry](fuel-entry.md). Read-only. |
| Status | `status` | Select |  | Starts as Draft. Nothing in the app changes it afterwards; use the document status (Draft, Submitted, Cancelled) instead. Options: `Draft`, `Submitted`, `Approved`, `Cancelled`. Default `Draft`. Shown in list view. |
| Notes | `notes` | Small Text |  | Free text. |

### Child table: Fuel Entry Item

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Fuel Item | `fuel_item` | Link | Yes | Fuel Item to issue, receive or transfer. Links to Item. Shown in list view. |
| Item Name | `item_name` | Data |  | Item name, copied from the Item. Read-only. Fetched from `fuel_item.item_name`. Shown in list view. |
| Quantity (L) | `qty` | Float | Yes | Litres. The unit is the item's stock unit. Shown in list view. |
| UOM | `uom` | Link |  | Unit of measure, copied from the Item. Links to UOM. Default `Liter`. Read-only. Fetched from `fuel_item.stock_uom`. |
| Source Warehouse | `s_warehouse` | Link |  | Tank the fuel leaves. Defaults to the header Default Source Warehouse. It must be marked Is Fuel Storage Tank. Links to Warehouse. Shown in list view. |
| Available Stock (L) | `stock_balance` | Float |  | Litres in the Source Warehouse now, shown for reference. Read-only. |
| Valuation Rate | `valuation_rate` | Currency |  | Current valuation rate of the item in that warehouse. Read-only. |
| Rate | `rate` | Currency |  | Price per litre. Defaults to the valuation rate when empty. Shown in list view. |
| Amount | `amount` | Currency |  | Quantity multiplied by rate. Calculated on save. Read-only. Shown in list view. |

## What happens when you save

Checks run in this order.

1. **Default warehouse.** The header Default Source Warehouse is copied to rows that have none, and must be marked **Is Fuel Storage Tank** on the Warehouse. Otherwise you see `Warehouse {0} is not configured as fuel storage. Enable 'Is Fuel Storage' in Warehouse settings.`
2. **Odometer.** An odometer lower than the vehicle's last odometer is refused: `Odometer reading 100 km cannot be less than the previous reading 99099 km`.
3. **Items.** With no rows you see `At least one fuel item is required`. For an Issue, Transfer or Adjustment each row's Source Warehouse must be a fuel tank (`Warehouse {0} is not configured as fuel storage`) and must hold enough fuel: `Insufficient fuel in Demo Depot Diesel Tank - C. Available: 38514.0L, Required: 99999L`. Only Internal Tank entries are checked.
4. **Trip.** A Trip that is not Draft, Planned or In Progress is refused: `Cannot link fuel to Trip TRIP-2026-0032 with status Completed`.
5. **Rows.** The rate defaults to the item's valuation rate, the amount is quantity times rate, and the row shows the current stock balance.
6. **Totals.** Total Quantity and Total Amount are summed, and the hidden header item, quantity, rate and amount copy the rows.
7. **Telematics.** When the vehicle has a telematics device and you entered a level before fueling, the variance is worked out.

The form checks Vehicle (for an Issue) and To Warehouse (for a Tank Refill) before it saves; the server does not, so an entry created by import or API can be saved without them.

![Fuel Entry list with entry type, vehicle, quantity and status](../images/fuel-entry-04-list.png)

## What happens when you submit

- **Stock Entry.** For Internal Tank entries a Stock Entry of the type in the table above is created and submitted with the entry's posting date and time. It carries the `Fuel Entry` link and, for an Issue only, the vehicle. The alert `Stock Entry {0} created` appears and the entry's **Stock Entry** field is filled.
- **Odometer.** The vehicle's Last Odometer is raised when your reading is higher.
- **Pump.** For an Issue the pump's Total Dispensed grows by the entry quantity.
- **Trip.** For an Issue with no Trip, the vehicle's next Draft, Planned or In Progress Trip is linked and the message `Fuel linked to Trip {name}` appears. The Trip then counts the cost in its fuel total.
- **Telematics.** When the difference between the litres recorded and the telematics level is more than 5 L or more than 5 percent, a realtime `fuel_variance_alert` is sent.

## What happens when you cancel

Cancel the Fuel Entry and its Stock Entry is cancelled with it, and the entry is removed from the Trip. When a Trip still lists the entry, Cancel is refused with `Cannot delete or cancel because Trip TRIP-2026-0033 is linked with Fuel Entry FUEL-2026-0027`; see [Fuel entries](../workflows/fuel-entries.md).

The Posting Date and Time on the Stock Entry follow the Fuel Entry, so back-dated entries post back-dated stock.

## Server methods

The form calls three methods: `get_valuation_rate` (valuation rate of an item in a warehouse), `get_fuel_item_details` (item name, unit and group) and `get_fuel_balance` (litres in a tank).

## See also

- [Fuel entries workflow](../workflows/fuel-entries.md)
- [Fuel Pump](fuel-pump.md), [Daily Fuel Reconciliation](daily-fuel-reconciliation.md), [Tank Calibration Chart](tank-calibration-chart.md)
- [Trip](trip.md)
- [Fleet Settings](../getting-started/fleet-settings.md)
