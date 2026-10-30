---
title: eTIMS Branch User
order: 60
---

# eTIMS Branch User

`eTIMS Branch User` holds one KRA branch user and links it to a Frappe login. The **Register User** button sends the record to KRA through the `saveBhfUser` endpoint.

For how to register a branch user and the registration workflow, see [Branches](../getting-started/branches.md).

![New eTIMS Branch User form as it appears on the documentation site, which runs the older schema described below](../images/etims-branch-user-02-form.png)

> **Schema drift on existing sites.** The app ships two JSON files that both declare `"name": "eTIMS Branch User"`: `doctype/etims_branch_user/etims_branch_user.json` (modified 2025-07-20, the schema in the table below) and `doctype/etims_branch_item/etims_branch_item.json` (modified 2024-12-11, an older schema). The documentation site runs the **older** schema, as the screenshot shows: `user_id` is a Link to User, `password` is Small Text, it has **Registration ID** (`registration_id`) and **Modifier ID** (`modifier_id`), and it has no **KRA User ID** or **System User**. Check **Customize Form** for eTIMS Branch User on your own site to see which schema it has. The controller guards the `system_user` lookup with `has_field`, but `bhfUserSaveReq` reads `kra_user_id`, which is missing from the older schema; it then falls back to `user_id`.

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | No |
| Naming | Expression: `{user_id}` |
| Allow Rename | Yes |

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| User ID | `user_id` | Data | Yes | Becomes the document name. If no **KRA User ID** is set, it is sent as `userId` |
| KRA User ID | `kra_user_id` | Data (length 20) | Yes | Sent to KRA as `userId`. At most 20 characters (enforced in `validate`) |
| User Name | `user_name` | Data (length 14) | Yes | `fetch_from: user_id.full_name`. Sent as `userNm`. The field length is 14, so longer full names may not fit |
| Password | `password` | Data (length 255) | Yes | Sent as `pwd`. This is a plain **Data** field, not a Password field, so the value is stored and shown in clear text |
| Address | `address` | Small Text (length 200) | No | Sent as `adrs`. Shown only while `saved == 0` |
| Contact | `contact` | Data (length 20) | No | Sent as `cntc`. Shown only while `saved == 0` |
| Authority Code | `authority_code` | Data (length 100) | No | Sent as `authCd`. Shown only while `saved == 0`. KRA accepts at most 20 characters (see the pre-flight check) |
| Remark | `remark` | Long Text (length 2000) | No | Sent as `remark`. Shown only while `saved == 0` |
| In Use (Y/N) | `used_unused` | Data (length 1) | Yes | Sent as `useYn` |
| Registration Name | `registration_name` | Data (length 60) | Yes | Default `admin`. Sent as `regrNm`, and its first 20 characters as `regrId` |
| Modifier Name | `modifier_name` | Data (length 20) | Yes | Default `admin`. Sent as `modrNm`, and its first 20 characters as `modrId` |
| Saved | `saved` | Check | No | Read-only, default 0. Set to 1 after KRA accepts the user |
| Register User | `register_user` | Button | No | Calls `bhfUserSaveReq` |
| System User | `system_user` | Link → User | Yes | The Frappe login of this branch user. Filled from `user_id` when that is an existing User |

## Naming

The document `name` is set to `{user_id}` via `autoname: "format:{user_id}"`. Each user can have at most one `eTIMS Branch User` record (identified by their `user_id`).

## Permissions

| Role | Read | Write | Create | Delete | Export | Print | Email | Report | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

These are the only permission rows in the DocType JSON. The eTIMS roles have no rows here; see [Roles and Permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

### `validate()`

1. Works out the KRA user ID as `kra_user_id`, or `user_id` if that is empty. If it is longer than 20 characters, it throws:
   `KRA User ID '<id>' is <n> characters. The maximum KRA accepts is 20. Shorten 'KRA User ID' (or 'User ID' when that field is empty).`
2. If the DocType has no `system_user` field (a site that has not been migrated), it stops here.
3. If `system_user` is empty and `user_id` is the name of an existing `User`, it sets `system_user = user_id`.
4. If `system_user` is still empty, it shows an orange message titled **System User not set**: `Set 'System User' to the Frappe login of this branch user — it is required so eTIMS can recognise the creator/modifier when registering items.` The controller itself does not throw. Because `system_user` is mandatory (`reqd: 1`) in the DocType JSON, Frappe's mandatory check still stops the save.

### `bhfUserSaveReq()` (Register User button)

The form script calls this method with the screen frozen. It runs only while `saved != 1`; after that it does nothing.

1. Builds the authentication headers with `eTIMS.get_headers()`. These are `tin`, `bhfId` and `cmcKey` from the active `TIS Device Initialization` for the user's branch.
2. Builds the payload. `userId` is `kra_user_id`, or `user_id` if that is empty, cut to 20 characters. `regrId` and `modrId` are cut to 20. The other keys are sent unchanged.
3. **Pre-flight check:** if any of `pwd`, `cntc`, `authCd`, `useYn`, `regrId` or `modrId` is longer than 20 characters, it throws `These fields exceed KRA's 20-character limit: <field> (<n> chars), .... Shorten them and retry.` with the title **Field too long for KRA**.
4. Posts the payload directly with `requests.request("POST", eTIMS.tims_base_url() + "saveBhfUser", ...)`. This does **not** go through `KRAClient`, so it gets no retry, no circuit breaker, no Integration Request log and no timeout.
5. If `resultCd` is not `000`, it writes an Error Log titled **eTIMS Branch User register failed**, holding KRA's `resultMsg` and the length of every payload field, and returns `{"Error": resultMsg}`.
6. If the result is `000`, it sets `saved = 1`, saves, and returns `{"Success": resultMsg}`.
7. Any other exception is logged with the title **User Register** and raised again.

The form shows the returned key as the dialog title (`Success` or `Error`) and the value as the message. It uses a green indicator for both.

## Related pages

- [Branches](../getting-started/branches.md) — full workflow for registering branch users
- [eTIMS Branch Information](etims-branch-information.md) — looking up branch records from KRA
- [Roles and Permissions](../getting-started/roles-and-permissions.md)
