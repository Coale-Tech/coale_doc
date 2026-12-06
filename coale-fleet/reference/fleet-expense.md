---
title: Fleet Expense
order: 160
---

A Fleet Expense records a one-off overhead cost, charged either to one vehicle or shared across the whole fleet.

![Fleet Expense of 2,800 for equipment, charged directly to one vehicle](../images/fleet-expense-01-form.png)

- DocType: `Fleet Expense` (module Fleet Management), standard.
- Naming: `naming_series:`.
- Title field: `description`.
- Track changes: yes.
- Linked DocTypes: Vehicle, Department, Purchase Invoice, Journal Entry, Supplier, Cost Center.

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

The document is not submittable. Fleet Expense has no link in the sidebar; open it from search or at `/desk/fleet-expense`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | Yes | Series used to name the expense (FE-.YYYY.-.####). Options: `FE-.YYYY.-.####`. |
| Expense Date | `expense_date` | Date | Yes | Date the expense counts in. The Vehicle Cost Summary uses it. Default `Today`. Shown in list view. |
| Expense Category | `expense_category` | Select | Yes | Garage Facility, Utilities, Equipment, Tools, Administrative, IT Software or Other. Options: (blank), `Garage Facility`, `Utilities`, `Equipment`, `Tools`, `Administrative`, `IT Software`, `Other`. Shown in list view. |
| Description | `description` | Data | Yes | What was bought. Shown in list view. |
| Amount | `amount` | Currency | Yes | Amount of the expense. Shown in list view. |
| **Cost Attribution** | | Section | | |
| Vehicle | `vehicle` | Link |  | Vehicle the expense belongs to. Required for Direct. Links to Vehicle. |
| Vehicle Type | `vehicle_type` | Data |  | Vehicle type of the chosen vehicle, filled on save. |
| Fleet Department | `fleet_department` | Link |  | Fleet department the expense belongs to. Links to Department. |
| Allocation Method | `allocation_method` | Select |  | Direct charges the whole amount to the vehicle. Distributed divides it across all active vehicles. Options: (blank), `Direct`, `Distributed`. Default `Distributed`. |
| **Accounting Links** | | Section | | |
| Purchase Invoice | `purchase_invoice` | Link |  | Purchase Invoice, for reference. Links to Purchase Invoice. |
| Journal Entry | `journal_entry` | Link |  | Journal Entry, for reference. Links to Journal Entry. |
| Supplier | `supplier` | Link |  | Supplier of the expense. Links to Supplier. |
| Cost Center | `cost_center` | Link |  | ERPNext Cost Center. Links to Cost Center. |
| **Options** | | Section | | |
| Is Recurring | `is_recurring` | Check |  | Marks a repeating expense. Informational. Default `0`. |
| Notes | `notes` | Small Text |  | Free text. |

## Allocation

| Allocation Method | How the vehicle cost is built |
|---|---|
| Direct | The whole amount is counted for the chosen vehicle, in the period that contains the Expense Date |
| Distributed | The amount is divided by the number of active vehicles, and each vehicle counts its share in the period that contains the Expense Date |

Both feed **Allocated Overhead** in the [Vehicle Cost Summary](vehicle-cost-summary.md), next to the active [Fleet Cost Centers](fleet-cost-center.md).

![A new Distributed Fleet Expense with no vehicle](../images/fleet-costs-04-new-expense-distributed.png)

## What happens when you save

- `Vehicle is required when Allocation Method is Direct`.
- The Vehicle Type is copied from the vehicle.

![Validation message for a Direct expense without a vehicle](../images/fleet-costs-05-error-direct-needs-vehicle.png)

![Fleet Expense list with date, category, amount and vehicle](../images/fleet-expense-02-list.png)

## See also

- [Fleet costs workflow](../workflows/fleet-costs.md)
- [Fleet Cost Center](fleet-cost-center.md), [Vehicle Cost Summary](vehicle-cost-summary.md)
