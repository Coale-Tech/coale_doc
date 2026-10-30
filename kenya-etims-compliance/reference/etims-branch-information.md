---
title: eTIMS Branch Information
order: 40
---

# eTIMS Branch Information

`eTIMS Branch Information` is a search sheet. You enter a taxpayer PIN and a start date and time, then click **Search**, and KRA's branch list (`selectBhfList`) is loaded into the **Branch Details** table. It reads KRA data only and creates no other records. Use it to see which branch IDs (`bhfId`) KRA holds for a PIN before you create [Tax Branch Office](tax-branch-office.md) and [TIS Device Initialization](tis-device-initialization.md) records.

![eTIMS Branch Information form with Pin, Data From Datetime, the Search button and the Branch Details table](../images/etims-branch-information-01-form.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Single / child table / submittable | No / No / No |
| Naming | No `autoname`, so Frappe's default hash name |
| Allow Rename | Yes |
| Track Changes | Yes |

## Fields

| Section | Label | Fieldname | Type | Notes |
|---|---|---|---|---|
| 1. Search Branch Information | Pin | `tin` | Data | Sent as `tin` in the payload |
| | Data From Datetime | `data_from_datetime` | Datetime | Sent as `lastReqDt` (`YYYYMMDDHHMMSS`). **Required in practice:** it is parsed with `strptime`, so an empty value raises an error |
| | Search | `search_branch_info` | Button | Calls `bhfSearchReq` |
| | Branch Details | `branch_details_tab` | Table → [eTIMS Branch Item](etims-branch-item.md) | One row per branch returned |

## Permissions

| Role | Read | Write | Create | Delete | Print | Email | Share | Export | Report |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| Sales User | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |

There is no `can_sync_to_etims` check on this form.

## Controller behaviour (`bhfSearchReq`)

1. Clears `branch_details_tab` and saves the document.
2. Posts `{"tin": <tin>, "lastReqDt": <data_from_datetime>}` to `selectBhfList` through `KRAClient`. The request uses the authentication headers of the user's active device. A site with no active device gets the "No active TIS Device Initialization" error (see [Sandbox and Production](../getting-started/sandbox-and-production.md#when-there-is-no-active-device)).
3. `process_branch_information` maps each `bhfList` entry to a row. The mapping is on [eTIMS Branch Item](etims-branch-item.md).
4. A row is appended only if no `eTIMS Branch Item` row already exists **anywhere** with the same `pin` and `branch_office_id`. The document is saved after each append.
5. Returns `{"Success": "Branch search completed"}`. On a KRA error it returns `{"Error": <message>}`. `ValidationError`/`DoesNotExistError` are logged as **eTIMS: Branch Information failed** and return `Oops Bad Request!`.

The form script shows the result in a green dialog titled with the result key, then refreshes the table.

> **Known issue:** step 4 checks for duplicates across **all** `eTIMS Branch Item` rows, including rows on other Branch Information records. A branch that already appears on another record is not added to this one, so the table can come back empty even though KRA returned branches.

> **Unverified:** not exercised (production device). The behaviour above is taken from the code only.

The module also contains `get_tims_customer()`, which lists ERPNext Customers with `custom_is_registered = 0`. No button on this form calls it.

## Related pages

- [Branches](../getting-started/branches.md)
- [eTIMS Branch Item](etims-branch-item.md)
- [Tax Branch Office](tax-branch-office.md), [TIS Device Initialization](tis-device-initialization.md)
