---
title: eTIMS Branch Item
order: 50
---

# eTIMS Branch Item

`eTIMS Branch Item` is the child table behind the **Branch Details** table (`branch_details_tab`) on [eTIMS Branch Information](etims-branch-information.md). Each row is one branch returned by KRA `selectBhfList`. The search procedure is described on the parent page.

## Source discrepancy

The app's source folder `doctype/etims_branch_item/etims_branch_item.json` does **not** define this child table. It contains `"name": "eTIMS Branch User"` with the user fields (`user_id`, `kra_user_id`, `password`, ...). It is a copy of [eTIMS Branch User](etims-branch-user.md), not a child table.

On the documentation site, a DocType named `eTIMS Branch Item` exists in the database with `istable = 1` and module `Kenya Etims Compliance`. Its fields (read from `DocField` on the site) are listed below. They match exactly the keys that the controller writes in `process_branch_information`.

> **Unverified:** a fresh install from the current source has no file that defines `eTIMS Branch Item`. On such a site the **Branch Details** table, which points to `options: "eTIMS Branch Item"`, would refer to a missing DocType. The site used for these docs has the DocType left over from an earlier version of the app.

## Fields (as present on the site)

| Label | Fieldname | Type | KRA response key |
|---|---|---|---|
| PIN | `pin` | Data | `tin` |
| Branch Office ID | `branch_office_id` | Data | `bhfId` |
| Branch Office Name | `branch_office_name` | Data | `bhfNm` |
| Branch Status Code | `branch_status_code` | Data | `bhfSttsCd` |
| County Name | `county_name` | Data | `prvncNm` |
| Sub County Name | `sub_county_name` | Data | `dstrtNm` |
| Tax Locality Name | `tax_locality_name` | Data | `sctrNm` |
| Location Description | `location_description` | Data | `locDesc` |
| Manager Name | `manager_name` | Data | `mgrNm` |
| Manager Contact | `manager_contact` | Data | `mgrTelNo` |
| Manager Email | `manager_email` | Data | `mgrEmail` |
| Head Office Yes/No | `head_office_yesno` | Data | `hqYn` |

There is also a Column Break (`column_break_zryf`) after **Sub County Name**.

## Naming and permissions

This is a child table: rows are named by Frappe and have no permissions of their own. Access follows the parent [eTIMS Branch Information](etims-branch-information.md).

## Related pages

- [eTIMS Branch Information](etims-branch-information.md)
- [Branches](../getting-started/branches.md)
