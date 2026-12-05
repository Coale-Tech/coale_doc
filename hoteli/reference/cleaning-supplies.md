---
title: Cleaning Supplies
order: 40
---

A Cleaning Supplies document is a housekeeping request for consumables such as window cleaner or mopper heads. It lists the items and quantities, the warehouse they come from or go to, and the stock documents raised for them. Submitting a Request document creates a Material Request for the stores team; the stock transfer and issue that follow are recorded on the same document. The way supplies are issued against a task is described in [Housekeeping](../workflows/housekeeping.md); the document itself is created from the Desk list.

![Cleaning Supplies form for a room-cleaning request showing supply type, purpose, priority, warehouses and the supplies table](../images/cleaning-supplies-02-form.png)

![Cleaning Supplies list showing request title, status, supply type and ID](../images/cleaning-supplies-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Basic Information** *(section break)* | | | | |
| Series | `naming_series` | Select | Yes | Options: `CS-.YYYY.-`. Set only once. |
| Title | `title` | Data | No | Default `{supply_type}`. Hidden. |
| Supply Type | `supply_type` | Select | Yes | Options: `Request`, `Issue`, `Transfer`, `Return`. |
| Purpose | `purpose` | Select | Yes | Options: `Room Cleaning`, `Deep Cleaning`, `Maintenance`, `Restocking`, `Special Event`, `General Use`. Shown when `eval:in_list(['Request', 'Issue'], doc.supply_type)`. |
| Priority | `priority` | Select | No | Options: `Low`, `Medium`, `High`, `Urgent`. Default `Medium`. |
| Requested By | `requested_by` | Link | Yes | Link to **User**. Default `__user`. |
| Department | `department` | Link | No | Link to **Department**. Default `Housekeeping`. |
| Company | `company` | Link | Yes | Link to **Company**. |
| **Dates** *(section break)* | | | | |
| Transaction Date | `transaction_date` | Date | Yes | Default `Today`. |
| Required Date | `required_date` | Date | Yes |  |
| Schedule Date | `schedule_date` | Date | No |  |
| **Warehouse Details** *(section break)* | | | | |
| From Warehouse | `from_warehouse` | Link | No | Link to **Warehouse**. Shown when `eval:in_list(['Transfer', 'Issue'], doc.supply_type)`. |
| To Warehouse | `to_warehouse` | Link | No | Link to **Warehouse**. Shown when `eval:in_list(['Request', 'Transfer'], doc.supply_type)`. |
| **Cleaning Supplies** *(section break)* | | | | |
| Supplies | `supplies` | Table | Yes | Rows of **Cleaning Supplies Item**. |
| **ERP Integration** *(section break)* | | | | |
| Material Request | `material_request` | Link | No | Link to **Material Request**. Read-only. |
| Material Request Status | `material_request_status` | Data | No | Read-only. |
| Stock Entry (Transfer) | `stock_entry_transfer` | Link | No | Link to **Stock Entry**. Read-only. |
| Stock Entry (Issue) | `stock_entry_issue` | Link | No | Link to **Stock Entry**. Read-only. |
| Total Transfer Qty | `total_transfer_qty` | Float | No | Read-only. |
| Total Issued Qty | `total_issued_qty` | Float | No | Read-only. |
| **Status & Approval** *(section break)* | | | | |
| Status | `status` | Select | No | Options: `Draft`, `Submitted`, `Approved`, `Rejected`, `Issued`, `Partially Issued`, `Cancelled`. Default `Draft`. |
| % Issued | `per_issued` | Percent | No | Read-only. |
| Workflow State | `workflow_state` | Data | No | Hidden. |
| Approved By | `approved_by` | Link | No | Link to **User**. Read-only. |
| **Settings** *(tab break)* | | | | |
| Default Source Warehouse | `default_source_warehouse` | Link | No | Link to **Warehouse**. |
| Default Target Warehouse | `default_target_warehouse` | Link | No | Link to **Warehouse**. |
| Expense Account | `expense_account` | Link | No | Link to **Account**. |
| Cost Center | `cost_center` | Link | No | Link to **Cost Center**. |
| **Additional Information** *(tab break)* | | | | |
| Description | `description` | Text Editor | No |  |
| Remarks | `remarks` | Text | No |  |
| Amended From | `amended_from` | Link | No | Link to **Cleaning Supplies**. Read-only. |

## Child table: Supplies (`supplies`, DocType Cleaning Supplies Item)

Each row is one consumable item with the quantity requested. The transferred, issued and pending quantities and the row status are filled as stock moves.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Item Code | `item_code` | Link | Yes | Link to **Item**. |
| Item Name | `item_name` | Data | No | Fetched from `item_code.item_name`. Read-only. |
| Description | `description` | Text | No | Fetched from `item_code.description`. |
| Requested Qty | `qty` | Float | Yes |  |
| UOM | `uom` | Link | Yes | Link to **UOM**. |
| Rate | `rate` | Currency | No |  |
| Amount | `amount` | Currency | No | Read-only. |
| **Warehouse & Status** *(section break)* | | | | |
| Warehouse | `warehouse` | Link | No | Link to **Warehouse**. |
| Transferred Qty | `transferred_qty` | Float | No | Read-only. |
| Issued Qty | `issued_qty` | Float | No | Read-only. |
| Pending Qty | `pending_qty` | Float | No | Read-only. |
| Status | `status` | Select | No | Options: `Pending`, `Partially Issued`, `Issued`, `Cancelled`. Default `Pending`. Read-only. |

## Naming, structure and links

Module `hoteli`. Naming: `naming_series:`. Submittable (Draft, Submitted, Cancelled). Track changes is on (version history). Title field `title`. Default sort `modified` DESC. Links to: **Account**, **Cleaning Supplies**, **Company**, **Cost Center**, **Department**, **Material Request**, **Stock Entry**, **User**, **Warehouse**.

`Cleaning Supplies Item`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC. Links to: **Item**, **UOM**, **Warehouse**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping Staff | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

**On save (validate):** the title is set to `{Supply Type} - {Purpose}` (or `General` when there is no purpose). **Total Transfer Qty**, **Total Issued Qty** and **% Issued** are recalculated from the supplies rows.

**On submit:** when **Supply Type** is Request, the system creates and submits a Material Request of type Material Transfer. It copies the items, the **To Warehouse** (as the target), the **From Warehouse** (as the source warehouse) and the **Required Date**, then stores it in **Material Request** and **Material Request Status**. The message is `Material Request {name} created successfully`; if it cannot be created, the submit stops with `Error creating Material Request: {error}`. Other supply types do not create a Material Request.

**Stock documents:** the web app and API can create the follow-up documents from a submitted request:

| Step | What it creates | Errors |
|---|---|---|
| Material Request | A Material Transfer request for the stores team | `Material Request already exists for this cleaning supplies request` |
| Stock Entry (transfer) | A Stock Entry that moves the stock to the housekeeping warehouse, stored in **Stock Entry (Transfer)** | `Material Request is required to create Stock Entry`; `Stock Entry Transfer already exists for this cleaning supplies request` |
| Stock Entry (issue) | A Material Issue from the housekeeping warehouse, stored in **Stock Entry (Issue)** | `Stock Entry Transfer is required before creating Material Issue`; `Stock Entry Issue already exists for this cleaning supplies request` |

Only a Draft request can be deleted: `Only draft requests can be deleted`.

**Supplies issued against a task** do not use this document. When you issue supplies from a [Housekeeping Task](housekeeping-task.md), the system creates a Material Issue Stock Entry directly (see [Housekeeping](../workflows/housekeeping.md)).

## Related pages

- [Housekeeping](../workflows/housekeeping.md): task process and the supplies issued against tasks.
- [Housekeeping Task](housekeeping-task.md): the task that can link a Cleaning Supplies request.
- [Housekeeping Settings](housekeeping-settings.md): the default supplies warehouse.
- [Hotel Settings](hotel-settings.md): the housekeeping warehouse.
