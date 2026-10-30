---
title: eTIMS Insurance
order: 160
---

# eTIMS Insurance

Registers a branch insurance (insurer code, name and premium rate) with KRA through the `saveBhfInsurance` endpoint. Open it from **Master Data > eTIMS Insurance** in the eTIMS sidebar.

![New eTIMS Insurance form](../images/etims-insurance-02-form.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Naming | Random hash (no `autoname`) |
| Allow Rename | Yes |
| Track Changes | Yes |
| Submittable / child table | No / No |

## Fields

| Label | Fieldname | Type | Required | KRA key | Notes |
|---|---|---|---|---|---|
| Insurance Code | `insurance_code` | Data (10) | Yes | `isrccCd` | In list view |
| Insurance Name | `insurance_name` | Data (100) | Yes | `isrccNm` | In list view |
| Premium Rate | `premium_rate` | Int (3) | Yes | `isrcRt` | Whole numbers only. In list view |
| Used/UnUsed | `usedunused` | Data (1) | Yes | `useYn` | Enter `Y` or `N`. In list view |
| Registration ID | `registration_id` | Link User (20) | Yes | `regrId` | |
| Registration Name | `registration_name` | Data (60) | | `regrNm` | Read-only, fetched from `registration_id.full_name` |
| Modifier ID | `modifier_id` | Link User (20) | Yes | `modrId` | |
| Modifier Name | `modifier_name` | Data (60) | | `modrNm` | Read-only, fetched from `modifier_id.full_name` |
| Saved | `saved` | Check | | | Default 0. Shown only when it is 1. In list view |
| Update Branch Insurance Info | `update_branch_insurance_info` | Button | | | Calls `bhfInsuranceSaveReq` |

The registration and modifier IDs are ERPNext user IDs (email addresses) and are sent to KRA as such.

## Permissions

| Role | Read | Write | Create | Delete | Export | Report | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

No eTIMS role has a permission row.

## Controller behaviour

**Update Branch Insurance Info** calls `bhfInsuranceSaveReq()` with the screen frozen:

1. If `saved` is already 1, the method does nothing and returns no message.
2. Otherwise it posts the payload in the field table with `KRAClient().post("saveBhfInsurance")`, using the active device of the user's branch.
3. If KRA returns an error, the error text is returned and `saved` stays 0.
4. On success it sets `saved = 1`, saves, and returns "Insurance saved".
5. `frappe.ValidationError` and `frappe.DoesNotExistError` are logged as **eTIMS: Insurance Save failed** and return "Oops Bad Request!".

The form shows the reply in a dialog titled with the result key (`Success` or `Error`), always with a green indicator, then refreshes **Saved**.

When `saved` is 1, the method returns nothing, so the form script's `Object.keys(r.message)` fails in the browser and no dialog appears. This is an inference from the code. To send changes again, clear **Saved** first. The field is not read-only.

> **Unverified:** not exercised (production device).

## Related pages

- [eTIMS Settings](etims-settings.md)
- [TIS Device Initialization](tis-device-initialization.md)
