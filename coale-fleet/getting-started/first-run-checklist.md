---
title: First-Run Checklist
order: 22
---

Work through these steps once after [installing](installation.md) Coale Fleet. Each step links to the page that describes it in full. Steps 1 to 6 are enough to plan, run and cost a trip; steps 7 to 10 switch on the optional modules.

| # | Step | Where | Result |
|---|---|---|---|
| 1 | Give people roles | User, [Roles and Permissions](roles-and-permissions.md) | Fleet Manager for operations, Fleet User for read-only users |
| 2 | Confirm the company | Company | A default cash account (or a payable account on each trip) and a cost center exist; note the company abbreviation |
| 3 | Set an expense account on each Trip Expense Type | [Trip Expense Type](../reference/trip-expense-type.md) | Completing a trip can post its expenses (see [Trip Lifecycle](../workflows/trip-lifecycle.md)) |
| 4 | Create fuel Items | Item, Item Group `Fuel` | Items to issue from tanks and pumps |
| 5 | Create regions, locations, routes | [Routes and Locations](../workflows/routes-and-locations.md) | Origin and destination for trips |
| 6 | Create vehicles, trailers and drivers | [Vehicles and Assets](../workflows/vehicles-and-assets.md), [Drivers and Documents](../workflows/drivers-and-documents.md) | A fuel tank warehouse is created automatically for every vehicle that is not a trailer |
| 7 | Review and save [Fleet Settings](fleet-settings.md) | Fleet Settings | Stores the defaults; sets variance thresholds, reminder days, cost benchmark |
| 8 | Add fuel pumps and tank calibration | [Fuel Pumps and Tank Calibration](../workflows/fuel-pumps-and-tank-calibration.md) | Needed for internal-tank fuel and daily reconciliation |
| 9 | Connect Ruptela (optional) | Fleet Settings, [Ruptela Telematics](../workflows/ruptela-telematics.md) | Devices, events and positions flow in |
| 10 | Open the SPA | `/coale-fleet`, [Frontend Access](frontend-access.md) | The web application used by managers and drivers |

## Details

### 1. Roles

Add **Fleet Manager** to the people who run operations. Users with no fleet role cannot call Coale Fleet APIs and do not see the Coale Fleet entry on the Apps screen.

### 2. Company

Trips post their expense journal against the company on the trip. The credit side is the trip's **Payable Account**, or the company's **Default Cash Account** when that is empty. Cost centers come from each expense row or the trip's **Default Cost Center**.

The app builds names such as `Fuel - <abbr>` and `<plate> Fuel Tank - <abbr>` from the company abbreviation. If you want a different suffix, enter it in **Custom Company Abbreviation** in Fleet Settings before creating vehicles.

### 3. Trip Expense Types

The seven starter types (Fuel, Toll, Parking, Food & Meals, Repairs, Accommodation, Other) have no expense account. Open each one you plan to use and set the account. The type named **Fuel** must have an account because fuel bought at external stations is posted to it.

### 4. Fuel items

The starter data includes the Item Group `Fuel`. Create the diesel and petrol Items in it; fuel pumps and fuel entries use them.

### 6. Vehicles

Creating a Vehicle creates the parent warehouse `Fuel - <abbr>` the first time (group, type Transit) and a child warehouse `<plate> Fuel Tank - <abbr>`, and links it in **Fuel Tank Warehouse**. **Vehicle Type** is mandatory: Truck, Trailer, Light Vehicle, Bus or Motorcycle. Only a Truck may have a **Default Trailer**, and that trailer must itself be of type Trailer.

### 7. Settings that matter on day one

Open Fleet Settings and save it once, even if you change nothing: this stores the default values for login protection, audit logging, request retries and timeout, and the other fields described in the [field reference](fleet-settings.md#field-reference).

| Setting | Why |
|---|---|
| Default / Warning / Critical Variance Threshold | Classify each [Daily Fuel Reconciliation](../workflows/daily-fuel-reconciliation.md) as OK, Warning or Critical |
| Require Variance Explanation | Force a written reason on Warning and Critical reconciliations |
| Document Expiry Reminder (days), Maintenance Due Reminder (days) | Look-ahead for the daily reminder jobs |
| Benchmark Cost per KM | Target for the [Vehicle Cost Summary](../reference/vehicle-cost-summary.md) efficiency rating |
| Maintenance Department and Cost Allocation | Spread salary cost of a maintenance team across vehicles |

### 9. Ruptela

Enter the API key in Fleet Settings, tick **Enable Telematics Integration**, save, then press **Test Connection**. Leave **Enable Automatic Sync** on for the scheduled syncs, or off to sync manually with the buttons.

## Scheduler

Reminders, cost summaries, alert checks and telematics syncs run from the Frappe scheduler. Confirm that the scheduler is enabled for the site (`bench --site your-site.example enable-scheduler`). The jobs are listed in [Scheduled Jobs](../administration/scheduled-jobs.md).
