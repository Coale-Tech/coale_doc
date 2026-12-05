---
title: Production Log
order: 240
---

A Production Log is a note kept against one kitchen Work Order: the item produced, its status, when the entry was recorded, who operated, the workstation, the batch number and free-text notes. Kitchen managers use it to keep a short audit trail beside the Work Orders that the chef dashboard lists under **Production History**. Records are entered by hand in Desk at `/desk/production-log`. See [Chef dashboard and production](../workflows/chef-dashboard-and-production.md).

![Production Log list in Desk showing one completed log for a Work Order](../images/production-log-01-list.png)

![Production Log form for a completed Work Order with item, operator, batch number and notes](../images/production-log-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Work Order | `work_order` | Link | Yes | The Work Order this entry describes. Link to **Work Order**. Used as the title of the record. |
| Item Code | `item_code` | Link | Yes | Item that the Work Order produces. Link to **Item**. |
| Status | `status` | Select | Yes | Options: `Material Requested`, `In Production`, `Completed`, `Cancelled`, `On Hold`. |
| Timestamp | `timestamp` | Datetime | Yes | When the entry was recorded. Set to the current date and time on save when empty. |
| Notes | `notes` | Small Text | No | Free-text notes, for example the batch size or a quality remark. |
| Material Request | `material_request` | Link | No | Material Request that supplied the ingredients. Link to **Material Request**. |
| Production Time | `production_time` | Duration | No | Time taken to produce the batch. |
| Operator | `operator` | Link | No | User who ran the batch. Set to the logged-in user on save when empty. Link to **User**. |
| Equipment | `equipment` | Link | No | Workstation used. Link to **Workstation**. |
| Batch No | `batch_no` | Data | No | Batch number of the produced stock. |

## Naming, structure and links

Module `hoteli`. Naming: a random hash. Track changes is on (version history). Title field `work_order`. Default sort `timestamp` DESC. Renaming is allowed. Not submittable: a Production Log is saved and edited as an ordinary record. Links to: **Work Order**, **Item**, **Material Request**, **User**, **Workstation**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Kitchen User | Yes |  |  |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

`production_log.py` runs on save (`validate`):

- **Timestamp** is set to now when it is empty.
- **Operator** is set to the logged-in user when it is empty.

The Production Log does not change the Work Order. The Work Order itself is created and completed by the point-of-sale and chef workflows, and the **Production History** tab reads Work Orders and their Stock Entries directly. There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Chef dashboard and production](../workflows/chef-dashboard-and-production.md), [Chef Settings](chef-settings.md), [Repack Yield Report](../reports/repack-yield-report.md).
