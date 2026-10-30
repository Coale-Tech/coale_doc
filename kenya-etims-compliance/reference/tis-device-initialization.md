---
title: TIS Device Initialization
order: 460
---

# TIS Device Initialization

One record per branch device (OSCU/VSCU). It holds the company PIN, the KRA branch ID, the device serial number, the API mode (Sandbox or Production) and the credentials KRA returns when the device is initialised. Every authenticated KRA call made by the app reads `tin`, `bhfId` and `cmcKey` from the **active** record for the user's branch; see [Branches](../getting-started/branches.md) for how the branch is chosen.

Open it from **Configuration > TIS Device Initialization** in the eTIMS sidebar.

![New TIS Device Initialization form. Company and PIN were cleared before the screenshot](../images/tis-device-initialization-01-new-form.png)

On a new form **Company** is filled with the default company and **PIN** is fetched from that company's Tax ID. The read-only **PIN** and the collapsible **Credentials** section stay hidden while they are empty.

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Naming | `autoname: "format: {pin}-{branch_id}"`, naming rule "Expression (old style)". The JSON has a space after `format:`; see the note below |
| Allow Rename | Yes |
| Track Changes | Yes |
| Submittable / child table | No / No |
| Sort | `modified` |

> **Unverified:** whether the space after `format:` ends up in the record name. Names of existing records were not inspected, to avoid exposing the PIN.

## Fields

| Label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| PIN | `pin` | Data (11) | Yes | Read-only. `fetch_from: company.tax_id`, fetched only if empty. In list view |
| Branch ID | `branch_id` | Link [Tax Branch Office](tax-branch-office.md) (2) | Yes | In list view |
| Device Serial Number | `device_serial_number` | Data (100) | Yes | In list view |
| Initialize Device | `verify_device` | Button | | Runs `deviceVerificationReq` |
| *Credentials* | `section_break_xcij` | Section Break | | Collapsible |
| Communication Key | `communication_key` | Data | | Read-only. Shown only when `sales_control_unit_id` is set |
| Device ID | `device_id` | Data | | Read-only |
| Sales Control Unit ID | `sales_control_unit_id` | Data | | Read-only |
| MRC No | `mrc_no` | Data | | Read-only |
| Company | `company` | Link Company | Yes | |
| API Mode | `api_mode` | Select: blank, `Sandbox`, `Production` | | Chooses the KRA URL for this branch. Blank is treated as Sandbox by **Initialize Device** |
| Active | `active` | Check | | Default 0. Only active records are used by the app. In list view |
| *Other Settings* | `other_settings_section` | Section Break | | |
| Last Sales Invoice Number | `last_sales_invoice_number` | Int | | Seed for sales invoice numbering |
| Last Purchase Invoice Number | `last_purchase_invoice_number` | Int | | Seed for purchase invoice numbering |
| Last Stock Release Number | `last_stock_release_number` | Int | | Seed for stock release numbering |
| Default Sales Warehouse | `default_sales_warehouse` | Link Warehouse | | |
| Default Stores Warehouse | `default_stores_warehouse` | Link Warehouse | | |
| Last Z Report Date | `custom_last_z_report_date` | Custom field | | Added by the app's install code, not by the DocType JSON. Used by the X/Z daily reports |

The **Last ... Number** fields are seed values. `get_last_inv_number` in `sales_invoice.py` and `purchase_invoice.py` locks the device row with `SELECT ... FOR UPDATE` and uses the higher of the seed and the last number already used on the branch.

## Permissions

| Role | Read | Write | Create | Delete | Export | Report | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | | | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Manager | Yes | Yes | Yes | | Yes | Yes | Yes | Yes | Yes |
| eTIMS Auditor | Yes | | | | Yes | Yes | Yes | | |
| Sales User, Purchase User, Stock User | Yes | Yes | Yes | | Yes | Yes | Yes | Yes | Yes |

Sales, Purchase and Stock Users can create devices and edit their credentials.

## Controller behaviour

### Initialize Device (`deviceVerificationReq`)

The button calls the whitelisted method with the screen frozen.

1. It builds the payload `{"tin": pin, "bhfId": branch_id, "dvcSrlNo": device_serial_number}`.
2. It creates a `KRAClient` for the branch, points it at `get_api_url(api_mode or "Sandbox")`, and posts to `selectInitOsdcInfo` with `require_auth=False` (this endpoint needs no communication key).
3. If KRA returns an error, the error text is returned and nothing is saved.
4. On success it copies `info.cmcKey`, `info.dvcId`, `info.sdcId` and `info.mrcNo` into `communication_key`, `device_id`, `sales_control_unit_id` and `mrc_no`. It then calls `save_communication_key`, which creates or updates the [TIS Communication Key](tis-communication-key.md) for this `branch_id`.
5. It saves the record and returns "Device verification completed".
6. Only `frappe.ValidationError` and `frappe.DoesNotExistError` are caught. They are logged as **eTIMS: TIS Device Verification failed** and the user sees "Device initialization failed. Check Error Log for details."

The form shows the reply in a dialog titled with the result key: green for `Success`, red otherwise. It then refreshes the four credential fields.

The record is saved by step 5 even when KRA returns a success without `info`.

> **Unverified:** not exercised (production device).

### `refresh_org_info`

The controller and form script both define `refresh_org_info`, which calls `organization.get_org_user_info` and shows the result. The DocType has no button with that fieldname, so it cannot be triggered from the form.

## Related pages

- [Sandbox and Production](../getting-started/sandbox-and-production.md)
- [Branches](../getting-started/branches.md)
- [Setup Wizard](../getting-started/setup-wizard.md)
- [Tax Branch Office](tax-branch-office.md)
- [TIS Communication Key](tis-communication-key.md)
