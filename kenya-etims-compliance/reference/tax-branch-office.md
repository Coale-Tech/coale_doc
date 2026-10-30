---
title: Tax Branch Office
order: 440
---

# Tax Branch Office

A KRA branch ID (`bhfId`, for example `00` for the head office) as a record. Other records link to it:

- the `User Permission` that assigns a user to a branch;
- `branch_id` on [TIS Device Initialization](tis-device-initialization.md) and [TIS Communication Key](tis-communication-key.md);
- the `custom_tax_branch_office` fields on Sales Invoice, Purchase Invoice and Warehouse, and `custom_target_tax_branch_office` on Stock Entry.

Open it from **Configuration > Tax Branch Office** in the eTIMS sidebar.

![Tax Branch Office list with branches 00 and 02](../images/tax-branch-office-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Naming | `format:{branch_id}`, so the record name is the branch ID |
| Allow Rename | No |
| Track Changes | Yes |
| Submittable / child table | No / No |

## Fields

| Label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Branch ID | `branch_id` | Data | Yes | In list view. Use KRA's two-character ID |

## Permissions

| Role | Read | Write | Create | Delete | Export | Report | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | | Yes | Yes | Yes | Yes | Yes |
| eTIMS Auditor | Yes | | | | Yes | Yes | Yes | | |

## Controller behaviour

The Python controller and the form script are empty. The [Setup Wizard](../getting-started/setup-wizard.md) creates the record in step 3 if it does not exist. Otherwise create it by hand before the device. The branch ID is not checked against KRA.

## Related pages

- [Branches](../getting-started/branches.md)
- [TIS Device Initialization](tis-device-initialization.md)
