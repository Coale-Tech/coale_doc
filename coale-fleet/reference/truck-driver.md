---
title: Truck Driver
order: 250
---

A Truck Driver is a simple driver card from the older maintenance module: name, phone number, status and a table of document attachments. It is separate from the [Driver](driver.md) record that the rest of Coale Fleet uses.

![Truck Driver form with name, status, phone number and driver documents table](../images/truck-driver-01-form.png)

- DocType: `Truck Driver` (module Fleet Maintainance), standard.
- Naming: `format:Driver-{YYYY}-{####}`.
- Title field: `full_name`.
- Track changes: yes.
- Linked DocTypes: Employee, [Document Attachments](fleet-work-order.md).

## Behaviour

- Full Name, Status and Cellphone Number are required. Status is Active, Suspended or Left.
- **Employee** optionally links the card to an HR Employee.
- **In Trip?** is read-only. Nothing in Coale Fleet sets it.
- The **Driver's Document** table stores a document name, a [Fleet Document Type](fleet-document-type.md), a file and an expiry date. It uses the Document Attachments table also described under [Fleet Work Order](fleet-work-order.md#document-attachments). Expiry dates in this table are not monitored by the reminder jobs; use the **Documents** table on [Driver](driver.md) for that.
- No other DocType or job refers to Truck Driver. Use [Driver](driver.md) for trips, inspections, behaviour scoring and alerts.

![Truck Driver list](../images/truck-driver-02-list.png)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Driver Personal Information** | | Section | | |
| Full Name | `full_name` | Data | Yes | Shown in list view. |
| Status | `status` | Select | Yes | Options: `Active`, `Suspended`, `Left`. Shown in list view. |
| Image | `image` | Attach Image |  | Hidden. |
| Address | `address` | Small Text |  |  |
| Employee | `employee` | Link |  | Links to Employee. |
| In Trip? | `in_trip` | Check |  | Default `0`. Read-only. |
| Cellphone Number | `cell_number` | Data | Yes | Unique. |
| **Driver's Document** | | Section | | |
| drivers_document | `drivers_document` | Table |  | Child table of [Document Attachments](fleet-work-order.md). |

### Driver's documents

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document Name | `document_name` | Data | Yes | Name of the document. Shown in list view. |
| Document Type | `document_type` | Link |  | Fleet Document Type. Links to [Fleet Document Type](fleet-document-type.md). Shown in list view. |
| Attachment | `attachment` | Attach |  | Scanned file. Shown in list view. |
| Expiry Date | `expiry_date` | Date |  | Date the document expires. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes |  |  |  |  |  | Yes | Yes |
| HR User | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| HR Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |

## See also

- [Driver](driver.md)
- [Fleet Document Type](fleet-document-type.md)
- [Drivers and documents workflow](../workflows/drivers-and-documents.md)
