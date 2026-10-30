---
title: TIS Communication Key
order: 450
---

# TIS Communication Key

A copy of each branch's communication key (`cmcKey`), written when a device is initialised. **No code reads it:** the key sent to KRA in request headers always comes from `TIS Device Initialization.communication_key`. Treat this DocType as a record of the last key received; editing it changes nothing.

Open it from **Configuration > TIS Communication Key** in the eTIMS sidebar.

![TIS Communication Key list, one record](../images/tis-communication-key-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Naming | Random hash (no `autoname`) |
| Allow Rename | Yes |
| Track Changes | Yes |
| Submittable / child table | No / No |

## Fields

| Label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Branch ID | `branch_id` | Link [Tax Branch Office](tax-branch-office.md) | No | |
| Communication Key | `communication_key` | Data | No | Plain text, not a Password field |

## Permissions

| Role | Read | Write | Create | Delete | Export | Report | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | | Yes | Yes | Yes | Yes | Yes |
| eTIMS Auditor | Yes | | | | Yes | Yes | Yes | | |

Because the key is plain text, any Sales User can read and export it.

## Controller behaviour

The DocType's own controller and form script are empty. Records are written by `save_communication_key(comKey, branch_id)` in `tis_device_initialization.py`, called from **Initialize Device**:

- if a record with this `branch_id` exists, its `communication_key` is replaced and the record is saved;
- otherwise a new record is inserted.

## Related pages

- [TIS Device Initialization](tis-device-initialization.md)
