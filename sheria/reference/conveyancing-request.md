---
title: Conveyancing Request
order: 10
---

A Conveyancing Request tracks one property transaction the firm handles for a client: a sale, purchase, lease, transfer, mortgage or subdivision. It records the property and title details, and carries a vetting checklist whose completion gates the later stages. For the process see [Legal advisory](../workflows/legal-advisory.md).

![A Conveyancing Request in Desk](../images/conveyancing-request-01-form.png)

![The Conveyancing Request list in Desk](../images/conveyancing-request-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Transaction Type | `transaction_type` | Select | Yes | Kind of transaction. Required. Options: `Sale`, `Purchase`, `Lease`, `Transfer`, `Mortgage`, `Subdivision`. |
| Status | `status` | Select |  | Stage of the matter. Moving to Pending Registration, Registered or Completed through `advance_conveyancing_status` needs a complete checklist (see Controller behaviour). Editing the field directly does not check it. Options: `Request Received`, `Under Vetting`, `Documents Prepared`, `Pending Registration`, `Registered`, `Completed`, `Rejected`. Default: `Request Received`. |
| Client | `client` | Link | Yes | The client, a **Customer**. Required. |
| Assigned Lawyer | `assigned_lawyer` | Link |  | The responsible **Employee**. |
| Property Description | `property_description` | Text Editor | Yes | Description of the property. Required. |
| Title Deed Number | `title_deed_number` | Data |  | Title deed or parcel number. |
| County | `county` | Data |  | County where the property lies. |
| Land Registry / Office | `registry` | Data |  | Land registry or office that handles the registration. |
| Estimated Value | `estimated_value` | Currency |  | Estimated transaction value. |
| Target Completion Date | `target_completion_date` | Date |  | Date the firm aims to complete by. |
| Registration Confirmed On | `registration_confirmed_on` | Date |  | Date registration was confirmed; set to today when the status becomes Registered through `advance_conveyancing_status`; otherwise enter it by hand. |
| Checklist Progress | `checklist_progress` | Percent |  | Percent of checklist items ticked. Read-only; recalculated on save. Read-only. |
| Checklist | `checklist` | Table |  | Vetting checklist; see Child table: Conveyancing Checklist Item below. |
| Notes | `notes` | Text Editor |  | Free notes. |

### Child table: Conveyancing Checklist Item

#### Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Item | `item_description` | Data | Yes | The check to perform. Required. |
| Completed | `is_completed` | Check |  | Tick when done. Ticking stamps **Completed By** and **Completed On**; unticking clears both. Default: `0`. |
| Completed By | `completed_by` | Data |  | User who ticked the item. Read-only. |
| Completed On | `completed_on` | Datetime |  | When the item was ticked. Read-only. |
| Notes | `notes` | Text |  | Notes on the check. |

## Naming and type

- DocType: `Conveyancing Request` (module Legal Advisory); child DocType `Conveyancing Checklist Item`.
- Naming: series `CONV-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |
| Client | Yes |  |  |  |  |

## Controller behaviour

- **Before insert:** a new request receives eight default checklist items if none were entered: title search, encumbrance check, rates clearance, land rent clearance, stamp duty computation, ID/KYC verification, mutation or land control board consent, and approval of charge.
- **On save:** **Checklist Progress** is recalculated as the share of items ticked.
- **Status gate** (`advance_conveyancing_status(name, new_status)`, a whitelisted method): a move to Pending Registration, Registered or Completed is refused unless the checklist has items and all are ticked. Messages: `Cannot move to {0}: vetting checklist is empty.` and `Cannot move to {0}: {1} checklist item(s) are incomplete ({2}).` Moving to Registered sets **Registration Confirmed On** to today.
- `get_conveyancing_progress(name)` returns the progress figures for the request.

## Related pages

- [Legal advisory](../workflows/legal-advisory.md)
- [Legal Opinion](legal-opinion.md)
- [Legislative Draft](legislative-draft.md)
