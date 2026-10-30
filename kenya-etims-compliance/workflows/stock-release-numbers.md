---
title: Stock Release Numbers
order: 30
---

# Stock Release Numbers

A Stock Release Number (SAR) is a sequential identifier assigned to each stock movement reported to KRA eTIMS. Every stockIO payload requires a SAR number. This page explains the SAR type codes, how SAR numbers are generated, and how to manage the **eTIMS Stock Release Number** DocType.

## What is a SAR type?

KRA eTIMS uses a two-character code called the **SAR Type** (`regTyCd`) on every stock IO payload. It tells KRA what kind of stock movement is being reported. The app supports seven SAR types:

| Code | Meaning | When used |
|------|---------|-----------|
| `11` | Sales | Default for sales transactions (Stock Release Number linked to a Sales Invoice). |
| `02` | Purchase | Default for purchase transactions (Stock Release Number linked to a Purchase Invoice). |
| `03` | Sales Return (Full) | Stock returned by a customer — full credit note. |
| `04` | Stock Transfer (In) | Receiving branch in an inter-branch transfer. |
| `06` | Material Receipt | Standard goods-received-note; non-import stock entry to a warehouse. |
| `12` | Purchase Return | Stock returned to a supplier. |
| `13` | Inter-Branch Transfer (Out) | Source branch in an inter-branch transfer. |

## Default SAR types in eTIMS Settings

Three fields in **eTIMS Settings → General Settings** set the defaults used when the code auto-picks a SAR type:

| Setting field | Fieldname | Default | Description |
|---------------|-----------|---------|-------------|
| Default SAR Type – Sales | `default_sar_type_sales` | `11` | Used for Stock Release Numbers linked to Sales Invoices. |
| Default SAR Type – Purchase | `default_sar_type_purchase` | `02` | Used for Stock Release Numbers linked to Purchase Invoices. |
| Default SAR Type – Stock Entry | `default_sar_type_stock_entry` | `06` | Returned by `get_sar_type_for_doctype("Stock Entry")`. Not read by the Stock Entry sync in `stock.py`. |

The `get_sar_type_for_doctype()` function in `etims_settings.py` maps a reference DocType to its default SAR type using these settings (`Sales Invoice` → sales default, `Purchase Invoice` → purchase default, `Stock Entry` → stock entry default, anything else → `11`). Its only caller is `on_submit()` of the Stock Release Number controller, which does not run (see the warning below). The Stock Entry sync in `stock.py` does not read these settings: it hardcodes `01` for import stock, `06` for other material receipts and `13`/`04` for inter-branch transfers. The only setting with a live effect is `default_sar_type_sales`, which `sync_stock_release_number()` uses when it is called without a `sar_type`. The purchase and stock entry defaults are not used by any code path that runs.

## Auto sync

**Enable Auto Sync** (`enable_auto_sync`, default `1`) in eTIMS Settings is read only by `on_submit()` of the **eTIMS Stock Release Number** controller. Its description says it syncs Stock Release Numbers to KRA on submit.

> **Warning:** **eTIMS Stock Release Number** is not submittable (`is_submittable` is `0` in the DocType JSON and in the site's database). Records can only be saved, so `on_submit()` never runs, **Enable Auto Sync** has no effect, and the **Sync to eTIMS** button (shown only when `docstatus = 1`) never appears. To send a SAR number to KRA today, call `sync_stock_release_number()` directly, for example from **bench console** or a custom script. See [Calling the sync function directly](#calling-the-sync-function-directly).

## The eTIMS Stock Release Number DocType

Navigate to **eTIMS → Transactions → Stock Release Number**.

![eTIMS Stock Release Number sample record 00-9001 for Stock Entry MAT-STE-2026-00001, SAR Type 06, with the SAR type descriptions and the eTIMS Sync section](../images/stock-release-numbers-02-form.png)
*Sample record created for this page and then deleted, because the next SAR number is always the branch maximum plus one.*

Every call to `get_next_sar_number` (Sales Invoice, Purchase Invoice and Stock Entry payloads) inserts one of these records. Never create high test numbers on a live branch: they shift the sequence that KRA receives.

### Fields

| Field | Fieldname | Type | Required | Description |
|-------|-----------|------|----------|-------------|
| Tax Branch Office | `tax_branch_office` | Link → Tax Branch Office | — | The branch this SAR belongs to. Must match the current user's branch when RBAC is enabled. |
| Reference Type | `reference_type` | Link → DocType | — | The ERPNext document that generated this SAR (e.g. `Sales Invoice`, `Stock Entry`). |
| Reference | `reference` | Dynamic Link | — | Name of the specific reference document. |
| SR Number | `sr_number` | Int | — | The sequential stock release number. Must be positive and unique. |
| Original SR Number | `orginal_sr_number` | Int | — | The original SAR number being corrected or reversed. Defaults to `0` (no original). |
| SAR Type | `sar_type` | Select | — | One of: `11`, `02`, `03`, `04`, `06`, `12`, `13`. Default `11`. The field description shows the full mapping. |
| Synced to eTIMS | `synced_to_etims` | Check | — | Read-only. Set to 1 after a successful sync. |
| Sync Date | `sync_date` | Datetime | — | Read-only. Timestamp of the last successful sync. |
| Sync Status | `sync_status` | Select | — | Read-only. One of: Pending, Success, Failed. Default Pending. |

**Naming:** `{tax_branch_office}-{sr_number}` (e.g. `00-1042`).

**Submittable:** No. The controller defines `on_submit()`, but because the DocType is not submittable it is never called. Saved records stay in draft (`docstatus = 0`).

### Permissions

| Role | Read | Write | Create | Delete |
|------|------|-------|--------|--------|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| eTIMS Administrator | ✓ | ✓ | ✓ | ✓ |
| eTIMS Manager | ✓ | ✓ | ✓ | ✓ |
| eTIMS Store Keeper | ✓ | ✓ | ✓ | — |
| eTIMS Auditor | ✓ | — | — | — |
| Sales User | ✓ | ✓ | ✓ | — |
| Purchase User | ✓ | ✓ | ✓ | — |
| Stock User | ✓ | ✓ | ✓ | — |

Deletion also requires the user to be an eTIMS Administrator or Manager (`on_trash` validation in `etims_stock_release_number.py`).

## Controller behaviour

### `validate()`
If RBAC is enabled, `validate_branch_access(self)` checks that the current user is allowed to access the record's Tax Branch Office. Throws a permission error if not.

### `on_submit()` (unreachable)

This method is written to sync on submit, but it never runs because the DocType cannot be submitted. If the DocType is made submittable in a future release, it does the following:

1. Checks RBAC and `can_sync_to_etims()` — throws if the user lacks sync permission.
2. Checks `enable_auto_sync` in eTIMS Settings — returns without syncing if disabled.
3. Resolves `sar_type` from the record; falls back to `get_sar_type_for_doctype(self.reference_type)` if blank.
4. Calls `sync_stock_release_number(sr_number, orginal_sr_number, sar_type)`.
5. On success: sets `synced_to_etims = 1`, `sync_date = now`, `sync_status = "Success"`, saves.
6. On failure: sets `sync_status = "Failed"`, saves, then `frappe.throw()` with the error.

### `on_trash()`
Only eTIMS Administrators or Managers may delete a Stock Release Number record. Other users receive a permission error.

## Form buttons

The form script (`etims_stock_release_number.js`) adds two buttons under **Actions**:

- **Sync to eTIMS**: shown only when `synced_to_etims = 0` and `docstatus = 1`. Because records never reach `docstatus = 1`, this button does not appear. Its handler calls `sync_stock_release_number(sar_no, org_sar_no, sar_type || '11')` and then sets `synced_to_etims`, `sync_date` and `sync_status` on the form (the form must still be saved for the values to persist).
- **Search in eTIMS**: shown when `docstatus = 0` and **SR Number** is set, which means after you enter an SR number. It calls `search_stock_release_no(sar_no)` and shows the KRA response as JSON in a message box (green title `Success`, red otherwise).

## Calling the sync function directly

Because the form cannot submit, you can send a SAR number from **bench console** as a System Manager (or a user who passes `can_sync_to_etims`):

```python
from kenya_etims_compliance.custom_methods.stock_release import sync_stock_release_number
sync_stock_release_number(1042, 0, "06")
```

The function returns `{"Success": ...}` or `{"Error": ...}`. It does not update any **eTIMS Stock Release Number** record; set **Synced to eTIMS**, **Sync Date** and **Sync Status** yourself if you track the number there.

## The `sync_stock_release_number()` function

Located in `custom_methods/stock_release.py`. Accepts `sar_no`, `org_sar_no`, and `sar_type`. Steps:

1. Checks the caller has `can_sync_to_etims("eTIMS Stock Release Number")`.
2. Validates `sar_no > 0` and `org_sar_no >= 0` and `sar_type` is a non-empty string ≤ 10 characters.
3. If `sar_type` is not provided, reads `default_sar_type_sales` from eTIMS Settings.
4. Calls `eTIMS.stockReleaseNoSaveReq(sar_no, org_sar_no, sar_type)`.
5. Returns `{"Success": ...}` or `{"Error": ...}` and logs errors to Error Logging.

Additional whitelisted functions:
- `search_stock_release_no(sar_no, last_req_dt)` — calls `searchStockReleaseNo`.
- `get_stock_release_list(last_req_dt)` — calls `selectStockReleaseNoList`.

## Related pages

- [Stock Movements](stock-movements.md)
- [eTIMS Stock Release Number reference](../reference/etims-stock-release-number.md)
- [eTIMS Settings](../getting-started/etims-settings.md)
