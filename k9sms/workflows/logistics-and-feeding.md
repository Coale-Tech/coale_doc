---
title: Logistics and stock-integrated feeding
order: 60
---

The K9 Logistics module plans diets, logs each feeding and, on submit, consumes the food from ERPNext stock. It also keeps the vehicle register used for transport. References: [K9 Diet Plan](../reference/k9-diet-plan.md), [K9 Feeding Log](../reference/k9-feeding-log.md), [K9 Vehicle](../reference/k9-vehicle.md).

## 1. Diet plan

Open **K9 Logistics** > **K9 Diet Plan** > **New** (`DIET-.YYYY.-.#####`). Required: **K9 Profile**, **Plan Name**, **Start Date** (default today), **Meals Per Day** (default 2). Others: End Date, Daily Calories, Status (Active, Inactive, Completed; default Active), **Food Item** (free text name), **Daily Amount (grams)**, Special Instructions, Notes and a **Supplements** table (Supplement Item, Daily Amount, Frequency: Daily, Twice Daily, Weekly, As Needed).

![Diet plan form](../images/logistics-and-feeding-01-diet-plan-form.png)

On save the controller validates the dates and rejects overlapping plans for the dog, then creates an ERPNext **Item** for the food and each supplement if it does not exist yet (Item Groups under a `K9` group are created on demand, stock UOM `Kg`) and tells you which items were created, already existed or failed. Buttons on the form: **View Feeding Logs**, **Create Feeding Log**, **Check/Create All Items**.

## 2. Feeding log

Open **K9 Feeding Log** > **New** (`FEED-.YYYY.-.#####`). Required: **K9 Profile**, **Feeding Date** (cannot be in the future), **Meal Time**, **Actual Amount (grams)** (must be above zero).

| Field | Behaviour |
|-------|-----------|
| Diet Plan, Food Item, Planned Amount | On first save (`before_insert`) taken from the dog's active diet plan covering the date |
| Variance (grams, percent) | On every save: actual minus planned, and that as a percent of planned (rounded to 1 decimal); 0 when there is no planned amount |
| Warehouse | The warehouse from which the stock is consumed; leave empty to skip stock |
| Auto-create Item | Default on; creates the Item if the food item does not exist |
| Stock Entry Mandatory | Default off. When on, a failed stock entry blocks the submit |
| Stock Entry, Created, Creation Failed, Error Message | Written by the system |

![Feeding log form](../images/logistics-and-feeding-03-feeding-log-form.png)

![Feeding log list](../images/logistics-and-feeding-02-feeding-log-list.png)

### What submit does

When a Warehouse is set, **Submit** creates and submits an ERPNext **Stock Entry** of type `Material Consumption` for the Company from the user's defaults, one row: the food item, quantity = actual grams / 1000, UOM `kg`, source warehouse. The entry name is stored in **Stock Entry**. Transient database errors (deadlock, lock wait timeout, connection, timeout, temporarily unavailable) are retried up to `k9_stock_entry_max_retries` times (default 3) with a delay of `k9_stock_entry_retry_delay` seconds (default 2). Other failures set **Stock Entry Creation Failed** and store a user-friendly message; the feeding log is still submitted unless Stock Entry Mandatory is ticked. The form offers **View Stock Entry Error** and a retry action (`retry_stock_entry_creation`, only on submitted logs that have no entry yet).

Prerequisites the sandbox exposed:

| Error shown in the log | Fix |
|------------------------|-----|
| `Food Item not specified. Cannot create stock entry.` | Choose or plan a Food Item |
| `Date <date> is not in any active Fiscal Year` | Create the Fiscal Year |
| `Valuation Rate for the Item <item>, is required...` | Set a valuation rate on the Item (it is created with rate 0 by auto-create) |
| `Field k9_stock_entry_max_retries does not exist on System Settings` | Run the Feeding Log migration script ([Installation](../getting-started/installation.md)) |
| Stock Entry Type `Material Consumption` not found | Create that Stock Entry Type (it is not an ERPNext default) |

Feed and supplies can also be tracked as normal ERPNext stock; the **K9 Vehicle** register is separate.

## 3. Vehicle register

Open **K9 Vehicle** > **New**. Required: **Vehicle ID** (document name) and **Vehicle Type** (SUV, Sedan, Van, Truck, Motorcycle, Other). Optional: make, model, year, license plate, VIN, Status (Active, Maintenance, Retired), Assigned Handler, K9 compartment, heat alarm, remote door release, last sanitization, next maintenance due, GPS and temperature sensor ids, current temperature, last location. Vehicles with Next Maintenance Due inside 30 days appear in the unit readiness counts.

![Vehicle list](../images/logistics-and-feeding-04-vehicle-list.png)

## 4. Daily stock check

`check_stock_levels` runs daily at 08:00. It skips the run if the site has no Company or Fiscal Year, finds Items in item groups whose name contains `K9`, `K-9`, `Canine` or `Dog` that have a reorder level, compares them with Bin quantities and, for items below the level, creates Material Requests and Notification Logs and logs a summary.

## Troubleshooting

| Symptom | Cause |
|---------|-------|
| Variance always 0 | No diet plan or planned amount at first save |
| No stock movement | Warehouse empty on the log |
| Item not found | Auto-create off and the food item name is not an ERPNext Item |
