---
title: Tyre Retread
order: 225
---

A Tyre Retread records a tyre sent to a retreader: when it left, when it is due back, what it costs and whether it passed the quality check. Submitting a completed retread returns the tyre to stock with a longer life.

![Completed Tyre Retread with supplier, dates, tread depths, cost and quality check](../images/tyre-retread-01-form.png)

- DocType: `Tyre Retread` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: [Tyre](tyre.md), Supplier, Purchase Invoice.

Statuses are Sent, In Process, Completed and Failed. Retread types are Mold Cure, Pre-Cure and Both.

## Before you start

The tyre must already be in status **Retreading**. Use a [Tyre Movement](tyre-movement.md) of type Transfer to Retread to put it there. Otherwise saving gives `Tyre {0} must be in 'Retreading' status. Current status: {1}. Use Tyre Movement to transfer the tyre to retread first.`

A tyre that has used all its retreads cannot be retreaded again: `Tyre {0} has already been retreaded {1} times (max: {2}). Cannot retread again.` The limit is **Max Retreads Allowed** on the [Tyre](tyre.md), default 2.

**Tread Depth Before** is filled from the tyre.

## What submit does

| Status when submitted | Effect on the tyre |
|---|---|
| Completed with **Quality Check Passed** | Retread Count increases by one, tread depth becomes **Tread Depth After** (or the initial depth when empty), status Spare, condition Good |
| Failed | Status Scrap, condition Condemned |
| Sent or In Process | No change; the tyre stays Retreading |

The cost of a submitted retread is added to the tyre's total retread cost, cost per km and amortization.

Cancelling reverses the effect: a completed retread returns the tyre to Retreading with condition Fair and one retread fewer; a retread with status Failed returns it to Retreading with condition Poor.

> **Unverified:** None of the fields on a submitted retread can be edited, including **Status**. To record the outcome of a retread that was submitted as Sent, cancel it and amend it. The cancel and amend sequence was not completed on the verification site; the alternative is to set the final status while the document is still a draft, then submit it.

## Finding retreads in progress

Two whitelisted methods support lists and dashboards:

- `coale_fleet.fleet_management.doctype.tyre_retread.tyre_retread.get_tyres_in_retread` returns tyres currently at a retreader.
- `coale_fleet.fleet_management.doctype.tyre_retread.tyre_retread.get_overdue_retreads` returns submitted retreads whose status is Sent or In Process and whose **Expected Return Date** is before today.

A daily job also notifies Fleet Managers about overdue retreads. See [Fleet alerts](../workflows/fleet-alerts.md).

![Tyre Retread list with two submitted retreads](../images/tyre-retread-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Retread Details** | | Section | | |
| Naming Series | `naming_series` | Select | Yes | Series used to name the retread record. Options: `TRETR-.YYYY.-.####`. |
| Tyre | `tyre` | Link | Yes | Tyre sent for retreading. Its status must be Retreading. Links to [Tyre](tyre.md). Shown in list view. |
| Serial Number | `serial_number` | Data |  | Serial number of the tyre. Read-only. Fetched from `tyre.serial_number`. Shown in list view. |
| Tyre Brand | `tyre_brand` | Data |  | Brand of the tyre. Read-only. Fetched from `tyre.brand`. |
| Tyre Size | `tyre_size` | Data |  | Size of the tyre. Read-only. Fetched from `tyre.size`. |
| Status | `status` | Select | Yes | Progress of the retread: Sent, In Process, Completed or Failed. Completed and Failed change the tyre on submit. Options: `Sent`, `In Process`, `Completed`, `Failed`. Default `Sent`. Shown in list view. |
| Sent Date | `sent_date` | Date | Yes | Date the tyre left for the retreader. Default `Today`. Shown in list view. |
| Expected Return Date | `expected_return_date` | Date |  | Date the tyre is due back. Submitted records past this date appear as overdue. |
| Actual Return Date | `actual_return_date` | Date |  | Date the tyre came back. Shown when `eval:doc.status == 'Completed' \|\| doc.status == 'Failed'`. |
| **Supplier** | | Section | | |
| Supplier | `supplier` | Link | Yes | Retreading supplier. Links to Supplier. Shown in list view. |
| Supplier Name | `supplier_name` | Data |  | Name of the supplier. Read-only. Fetched from `supplier.supplier_name`. |
| Retread Type | `retread_type` | Select |  | Retread process used. Options: (blank), `Mold Cure`, `Pre-Cure`, `Both`. |
| **Measurements** | | Section | | |
| Tread Depth Before (mm) | `tread_depth_before_mm` | Float |  | Tread depth when sent. Filled from the tyre. |
| Tread Depth After (mm) | `tread_depth_after_mm` | Float |  | Tread depth after the retread. Written to the tyre when a passed retread is submitted; the tyre's initial depth is used when empty. Shown when `eval:doc.status == 'Completed'`. |
| **Cost** | | Section | | |
| Retread Cost | `cost` | Currency | Yes | Retread cost. Added to the tyre's cost per km and amortization once submitted. Shown in list view. |
| Purchase Invoice | `purchase_invoice` | Link |  | Supplier invoice for the retread. Links to Purchase Invoice. |
| **Quality** | | Section | | |
| Quality Check Passed | `quality_check_passed` | Check |  | Tick when the returned tyre passes inspection. Required for a Completed retread to return the tyre to stock. |
| Retread Warranty (Months) | `warranty_months` | Int |  | Warranty on the retread in months. |
| Quality Notes | `quality_notes` | Small Text |  | Findings from the quality check. |
| **Reference** | | Section | | |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Tyre Retread](tyre-retread.md). Read-only. |
| **Notes** | | Section | | |
| Notes | `notes` | Text Editor |  | Free notes. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes | Yes |  | Yes | Yes |

## See also

- [Tyre](tyre.md) and [Tyre Movement](tyre-movement.md)
- [Tyre retread workflow](../workflows/tyre-retread.md)
