---
title: Fleet Work Order
order: 230
---

A Fleet Work Order is the job card for servicing or repairing a vehicle: the problem, the parts used from stock, the labour and garage costs, and the dates it was started and finished. Submitting it issues the parts, posts the costs and marks the vehicle as in maintenance.

![Draft Fleet Work Order for a corrective job at an external garage](../images/fleet-work-order-01-form-draft-a.png)

![Parts, costs and totals of the same work order](../images/fleet-work-order-01-form-draft-b.png)

- DocType: `Fleet Work Order` (module Fleet Maintainance), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: Company, Vehicle, Asset Maintenance, Supplier, Employee, [Fleet Work Order Item](fleet-work-order.md), [Fleet Work Order Cost](fleet-work-order.md), Journal Entry, Stock Entry, Purchase Order, Asset Maintenance Log, [Tyre Inspection](tyre-inspection.md), [Trip](trip.md), [Truck and Trailer Inspection](truck-and-trailer-inspection.md).

Work orders also arrive from other documents. A [Tyre Inspection](tyre-inspection.md) with follow-up creates one, so does a [Truck and Trailer Inspection](truck-and-trailer-inspection.md) with a Fail result, and so does an [accident report](fleet-accident-report.md) for a vehicle that cannot be driven. The **Tyre Inspection**, **Source Inspection** and **Source Trip** fields show where it came from.

## Lifecycle

| Status | How it is reached |
|---|---|
| Draft | A new document |
| Pending | You submit the document |
| In Progress | **Start Work** on a submitted, Pending work order |
| Completed | **Complete Work** on an In Progress work order |
| Cancelled | You cancel the submitted document |

**Start Work** and **Complete Work** are buttons in the Coale Fleet web app (`/coale-fleet/work-orders/<name>`). The Desk form has no button for them; it shows the status and the **View** menu. In the web app, **Complete Work** asks for a description of the work done, which is stored in **Work Done**.

![Fleet Work Order list with draft, pending, in progress and completed work orders](../images/fleet-work-order-03-list.png)

## What happens when you save

- A **Scheduled Date** in the past on a new document shows `Scheduled date {0} is in the past`.
- If the vehicle is not linked to an Asset you see `Vehicle {0} is not linked to an Asset. Link an Asset for full maintenance tracking.` The work order still saves. Linking an Asset is needed only for the Asset Maintenance Log.
- Each part's amount is quantity multiplied by rate. **Parts Cost** is the sum of those amounts, **Service Cost** is the sum of the cost rows, and **Total Cost** is the two added together.
- Choosing an Item in the parts table fills the rate from the valuation rate in the chosen warehouse, then the Item's valuation rate, then its standard rate (`get_item_rate`).
- In the costs table, the expense account list shows only the company's expense accounts. Switching **Account Type** clears the other of Supplier and Expense Account.

## What submit does

1. Status becomes **Pending** if it was Draft.
2. **Parts:** a Material Issue Stock Entry is created and submitted for the rows that have a warehouse, with the message `Stock Entry {0} created for parts`. It is stored in **Stock Entry**.
3. **Costs:** a Journal Entry is created for the cost rows, debiting the expense accounts (or the company's default expense account) and crediting the suppliers, with the message `Journal Entry {0} created for costs`. It is stored in **Journal Entry**; use **View > View Journal Entry** to open it.
4. The vehicle's availability status becomes **In Maintenance**.

> **Unverified:** Posting the Journal Entry for work orders with cost rows could not be completed on the verification site; the behaviour above is taken from the source. Parts-only work orders were submitted, started and completed end to end.

## What completing does

- Status becomes Completed and **Completed On** is set. **Work Done** is stored when you give it.
- The vehicle's availability returns to Available and its **Last Service Date** becomes the completion date.
- When **Odometer Reading** is filled in, it is written to the vehicle's **Last Odometer**.
- If the work order has an **Asset Maintenance** and the vehicle has an Asset, an Asset Maintenance Log is created and stored in **Asset Maintenance Log**.

Cancelling a submitted work order cancels the Stock Entry and Journal Entry and sets the vehicle back to Available.

## Messages from the status buttons

| Message | When |
|---|---|
| `Work Order must be submitted before starting` | Start Work on a draft |
| `Work Order must be In Progress to complete` | Complete Work on a work order that is not In Progress |
| `Work Order must be started using the Start Work button before completing` | Complete Work when **Started On** is empty |

![A completed work order with its start and completion times](../images/fleet-work-order-02-form-completed-a.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Series used to name the work order. Options: `FWO-.YYYY.-.####`. Default `FWO-.YYYY.-.####`. |
| Company | `company` | Link | Yes | Company that owns the stock and accounting entries. Links to Company. Default `__user_company`. |
| **Work Order Details** | | Section | | |
| Vehicle | `vehicle` | Link | Yes | Vehicle being serviced. It is set to In Maintenance on submit. Links to Vehicle. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | Licence plate of the vehicle. Read-only. Fetched from `vehicle.license_plate`. |
| Maintenance Type | `maintenance_type` | Select | Yes | Preventive for scheduled servicing, Corrective for repairs, Emergency for urgent breakdown work. Options: (blank), `Preventive`, `Corrective`, `Emergency`. Shown in list view. |
| Status | `status` | Select |  | Draft until submitted, then Pending. Start Work sets In Progress and Complete Work sets Completed. Options: `Draft`, `Pending`, `In Progress`, `Completed`, `Cancelled`. Default `Draft`. Shown in list view. |
| Priority | `priority` | Select |  | Urgency of the job. Options: `Low`, `Medium`, `High`, `Urgent`. Default `Medium`. Shown in list view. |
| Asset Maintenance | `asset_maintenance` | Link |  | Optional Asset Maintenance schedule this job belongs to. Used to create an Asset Maintenance Log when the job is completed. Links to Asset Maintenance. |
| **Schedule** | | Section | | |
| Posting Date | `posting_date` | Date | Yes | Date of the work order. Default `Today`. |
| Scheduled Date | `scheduled_date` | Date | Yes | Planned date of the work. A date in the past on a new document shows a warning. Shown in list view. |
| Scheduled Time | `scheduled_time` | Time |  | Planned start time. |
| Started On | `started_on` | Datetime |  | Set by Start Work. |
| Completed On | `completed_on` | Datetime |  | Set by Complete Work. |
| **Problem** | | Section | | |
| Problem Description | `problem_description` | Text Editor |  | What is wrong or what service is due. |
| Odometer at Service (Km) | `odometer_reading` | Float |  | Vehicle odometer when the work is done. Written to the vehicle when the work is completed. |
| **Service Provider** | | Section | | |
| Service Location | `service_location` | Select |  | Where the work is done. Options: (blank), `Internal Workshop`, `External Garage`. |
| Supplier (External) | `supplier` | Link |  | Garage or service supplier for external work. Links to Supplier. Shown when `eval:doc.service_location=='External Garage'`. |
| Assigned Technician | `technician` | Link |  | Employee doing the work. Links to Employee. |
| Technician Name | `technician_name` | Data |  | Name of the technician. Read-only. Fetched from `technician.employee_name`. |
| **Parts** | | Section | | |
| Parts Used | `items` | Table |  | Spare parts used. Rows with a warehouse are issued from stock on submit. Child table of [Fleet Work Order Item](fleet-work-order.md). |
| **Costs** | | Section | | |
| Cost Items | `costs` | Table |  | Labour, service and other costs. They are posted to a Journal Entry on submit. Child table of [Fleet Work Order Cost](fleet-work-order.md). |
| **Cost Summary** | | Section | | |
| Parts Cost | `parts_cost` | Currency |  | Sum of the parts amounts. Read-only. |
| Service/Labor Cost | `service_cost` | Currency |  | Sum of the cost rows. Read-only. |
| Total Cost | `total_cost` | Currency |  | Parts cost plus service cost. Read-only. Shown in list view. |
| **Accounting** | | Section | | |
| Journal Entry | `journal_entry` | Link |  | Journal Entry for the cost rows. Links to Journal Entry. Read-only. |
| **Linked Transactions** | | Section | | |
| Stock Entry (Parts Issue) | `stock_entry` | Link |  | Material Issue Stock Entry for the parts. Links to Stock Entry. Read-only. |
| Purchase Order | `purchase_order` | Link |  | Purchase Order raised for the work, for reference. Links to Purchase Order. |
| Asset Maintenance Log | `asset_maintenance_log` | Link |  | Log created on completion when the vehicle is linked to an Asset. Links to Asset Maintenance Log. Read-only. |
| Tyre Inspection | `tyre_inspection` | Link |  | Tyre Inspection that created this work order. Links to [Tyre Inspection](tyre-inspection.md). Read-only. |
| Source Trip | `source_trip` | Link |  | Trip that triggered the inspection which created this work order. Links to [Trip](trip.md). Read-only. |
| Source Inspection | `source_inspection` | Link |  | Truck and Trailer Inspection that created this work order. Links to [Truck and Trailer Inspection](truck-and-trailer-inspection.md). Read-only. |
| **Completion** | | Section | | |
| Work Done | `work_done` | Text Editor |  | Summary of the work performed. Required to complete the work order. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Fleet Work Order](fleet-work-order.md). Read-only. |

### Parts used

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Item | `item_code` | Link | Yes | Spare part or consumable. Links to Item. Shown in list view. |
| Item Name | `item_name` | Data |  | Name of the item. Read-only. Fetched from `item_code.item_name`. |
| Qty | `qty` | Float | Yes | Quantity used. Default `1`. Shown in list view. |
| UOM | `uom` | Link |  | Unit of measure. Links to UOM. Fetched from `item_code.stock_uom`. |
| Warehouse | `warehouse` | Link |  | Warehouse the item is issued from. Leave empty to skip the stock issue for the row. Links to Warehouse. Shown in list view. |
| Rate | `rate` | Currency |  | Unit cost, filled from stock valuation when you pick the item. Shown in list view. |
| Amount | `amount` | Currency |  | Quantity multiplied by rate. Read-only. Shown in list view. |

### Costs

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Description | `description` | Data | Yes | What the cost is for. Shown in list view. |
| Cost Type | `cost_type` | Select | Yes | Kind of cost. Options: `Labor`, `Service`, `Tyre Repair`, `Other`. Default `Service`. Shown in list view. |
| Account Type | `account_type` | Select | Yes | Post to a supplier account or to an expense account. Options: `Supplier`, `Expense Account`. Default `Expense Account`. Shown in list view. |
| Supplier | `supplier` | Link |  | Supplier credited when Account Type is Supplier. Links to Supplier. Shown when `eval:doc.account_type=='Supplier'`. Required when `eval:doc.account_type=='Supplier'`. Shown in list view. |
| Expense Account | `expense_account` | Link |  | Account debited for the cost. Links to Account. Shown when `eval:doc.account_type=='Expense Account'`. Required when `eval:doc.account_type=='Expense Account'`. Shown in list view. |
| Amount | `amount` | Currency | Yes | Cost amount. Shown in list view. |

### Inspection items

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Inspection Area | `inspection_area` | Data |  | System inspected, for example Lighting or Brake System. Shown in list view. |
| Inspection Point | `inspection_point` | Data | Yes | The item checked, for example Headlights. Shown in list view. |
| Is Critical | `is_critical` | Check |  | A failed critical point raises the corrective work order priority to High. Default `0`. Shown in list view. |
| Result | `result` | Select |  | Pass, Fail or N/A. Rows left blank keep the inspection Incomplete. Options: (blank), `Pass`, `Fail`, `N/A`. Shown in list view. |
| Remarks | `remarks` | Small Text |  | Notes about the finding. Shown in list view. |

### Document attachments

This child table is shared with [Truck Driver](truck-driver.md); work orders do not use it.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document Name | `document_name` | Data | Yes | Name of the document. Shown in list view. |
| Document Type | `document_type` | Link |  | Fleet Document Type. Links to [Fleet Document Type](fleet-document-type.md). Shown in list view. |
| Attachment | `attachment` | Attach |  | Scanned file. Shown in list view. |
| Expiry Date | `expiry_date` | Date |  | Date the document expires. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes | Yes |  |  | Yes |

Parts used, costs, inspection items and document attachments: access follows the parent document.

## See also

- [Preventive maintenance workflow](../workflows/preventive-maintenance.md)
- [Tyre Inspection](tyre-inspection.md) and [Truck and Trailer Inspection](truck-and-trailer-inspection.md)
- [Fleet Accident Report](fleet-accident-report.md)
- [Fleet Alert](fleet-alert.md) for maintenance-due reminders
