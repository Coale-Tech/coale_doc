---
title: Handler assignment and kennels
order: 20
---

A dog is cared for by an HR **Employee** (the handler) and housed in a **K9 Kennel Facility**. The handler relationship is recorded as a submittable **K9 Handler Assignment**; the kennel is a master record linked from the profile. References: [K9 Handler Assignment](../reference/k9-handler-assignment.md), [K9 Kennel Facility](../reference/k9-kennel-facility.md).

## Assignment types

| Type | Updates the profile's Current Handler | Limit |
|------|----------------------------------------|-------|
| Primary | Yes, on submit | One ongoing Primary per dog; one Primary period at a time (overlap check) |
| Backup | No | One at a time for the dog |
| Temporary | No | One at a time for the dog |
| Training | No | One at a time for the dog |

The Backup Handler field on the profile is not written by a Backup assignment; set it on the profile's Assignment tab if you want it displayed.

## 1. Create the kennel

Open **K9 Management** > **Masters** > **K9 Kennel Facility** > **New**. Required: **Facility Name** (it is the document name), **Facility Type** (Primary Kennel, Field Kennel, Veterinary Facility, Training Center, Temporary Housing), **Capacity**. Optional: **Status** (Active, Inactive, Under Maintenance, default Active), **Warehouse** (link to an ERPNext Warehouse for feed and supplies), address, geolocation, **Contact Person** (a User) and **Contact Phone**.

![Kennel facility form](../images/handler-assignment-and-kennels-05-kennel-form.png)

![Kennel facility list](../images/handler-assignment-and-kennels-04-kennel-list.png)

The kennel has no controller logic: capacity is informational and is not compared with the number of dogs linked through **Home Kennel** on the profile.

## 2. Assign a handler

Open **K9 Management** > **Profiles** > **K9 Handler Assignment** > **New**. The name is `ASSIGN-.YYYY.-.#####`.

| Field | Required | Notes |
|-------|----------|-------|
| K9 Profile | Yes | |
| Handler | Yes | An Employee |
| Assignment Type | Yes | Primary, Backup, Temporary, Training |
| From Date | Yes | Default today. Must not be in the future |
| To Date | No | Blank means ongoing |
| Is Active | | Calculated on save from the dates: active when From Date is today or earlier and To Date is blank or not yet passed |
| Reason, Approved By, Notes | No | |

![Primary assignment form](../images/handler-assignment-and-kennels-02-assignment-form.png)

Save, then **Submit**. For a Primary assignment the submit updates the profile and posts a comment on it, with a green message *K9 Profile Updated*.

### Validation on save

| Rule | Message (title) |
|------|-----------------|
| From Date missing | `From Date is mandatory` |
| From Date later than today | `From Date cannot be in the future. For future assignments, please create a draft and submit on the assignment date.` |
| To Date before From Date | `To Date cannot be before From Date` |
| Dog is Retired, Deceased or Transferred | *K9 Not Eligible for Assignment*: `This K9 has been retired from service.` / `is deceased.` / `has been transferred to another organization.` |
| Another ongoing Primary assignment exists for the dog (no To Date) | *Active Assignment Exists*: `This K9 already has an ongoing Primary assignment (<name>). Please set an end date for the existing assignment before creating a new one.` |
| Another submitted Primary assignment overlaps the dates | *Primary Assignment Overlap Detected*: `This K9 already has an active Primary assignment during this period` |
| Non-Primary assignment of the same type already exists | *Assignment Conflict*: `A <type> assignment already exists for this K9 during this period. Only one <type> assignment is allowed at a time.` |
| Handler already holds the maximum Primary assignments | *Handler Capacity Exceeded*: `Handler <name> already has <n> active K9 assignment(s). The maximum allowed is <max>.` |

The capacity limit counts the handler's submitted, active **Primary** assignments. The limit is the value of the `k9_max_per_handler` field on Frappe System Settings when it exists and is non-zero, and otherwise **3** (see [System settings](../getting-started/system-settings.md#settings-outside-this-doctype)). One assignment below the limit the form shows an orange alert: `Warning: Handler <name> will have <n> active K9(s) after this assignment (maximum: <max>).`

### Changing the handler

No field on a submitted assignment is editable (none is marked Allow on Submit), so an ongoing Primary assignment can only be ended by cancelling it and amending it with a To Date.

1. Open the current Primary assignment, **Cancel** it, then **Amend**: set **To Date** to the last day of the old handler and submit. The profile's Current Handler is reverted by the cancel and set again by the amended document.
2. Create a new Primary assignment for the new handler with **From Date** the day after that To Date and submit. The profile's Current Handler becomes the new handler and the profile gets a comment `Handler changed from <old> to <new> via assignment <name>`.
3. A gap of more than one day between the two produces the yellow alert *Gap in Assignment Detected* (`There is a <n>-day gap between the previous assignment (ended <date>) and this one (starts <date>)`), which is a warning only.

The overlap rule is applied to submitted assignments, so the old ongoing assignment must be closed or cancelled before the new one is saved.

### Cancelling

Cancelling a Primary assignment reverts the profile to the previous Primary handler (the most recent earlier Primary assignment) or clears Current Handler if there is none; a message *Handler Reverted* or *Handler Cleared* is shown. Backup, Temporary and Training cancellations only remove the history record.

## 3. Backup assignment

A Backup assignment is created the same way with Assignment Type Backup. It does not count toward handler capacity and does not change the profile.

![Backup assignment form](../images/handler-assignment-and-kennels-03-backup-assignment-form.png)

## 4. List

![Handler assignments list](../images/handler-assignment-and-kennels-01-assignment-list.png)

## What the code records

Each submitted assignment writes a history comment on the K9 Profile (`Created`, with from and to dates, `Ongoing` when there is no To Date) and removes it on cancellation. Two whitelisted helpers exist for the UI and API: `get_active_handler`, `get_handler_active_assignments` and `check_handler_capacity` in the assignment module.

## Troubleshooting

| Symptom | Cause and fix |
|---------|---------------|
| Cannot assign: handler capacity | Handler already has the maximum Primary dogs. Reassign one or add the `k9_max_per_handler` field and set a higher value |
| Overlap error although the old assignment looks finished | The old assignment has no To Date. Cancel and amend it with an end date |
| Profile's handler empty after saving | The assignment is still a draft, or it is not of type Primary |
