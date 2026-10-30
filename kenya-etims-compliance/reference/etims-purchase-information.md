---
title: eTIMS Purchase Information
order: 80
---

# eTIMS Purchase Information

## Purpose

**eTIMS Purchase Information** is the screen you use to pull purchases (other taxpayers' sales to you) from KRA on demand. You pick a start date and time and click **Search Purchases**. Each purchase KRA returns becomes an [eTIMS Purchase Invoice](etims-purchase-invoice.md). See [KRA purchase pull](../workflows/kra-purchase-pull.md) for the full procedure.

Desk URL: `/desk/etims-purchase-information/new`

![eTIMS Purchase Information form](../images/kra-purchase-pull-01-purchase-information.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| 1. Search Purchase Information | `1_search_purchase_information_section` | Section Break | — | Layout. |
| Last Search Date and Time | `last_search_date_and_time` | Datetime | No | Set by the server after a successful search. |
| From Date and Time | `last_request_date` | Datetime | No | Sent to KRA as `lastReqDt`. KRA returns purchases recorded after this moment. |
| — | `column_break_xbgc` | Column Break | — | Layout. |
| Search Purchases | `search_purchases` | Button | — | Calls the document method `trnsPurchaseSalesReq`. |
| View Purchase Invoices | `view_purchase_invoices` | Button | — | Routes to the eTIMS Purchase Invoice list. |

## Naming and structure

- The JSON contains `"is_single": 1`, but Frappe reads `issingle`, so the DocType is a **normal (non-single) DocType**. The site's metadata confirms `issingle = 0`. Each saved search becomes a separate hash-named record.
- `allow_rename = 1`, track changes is on, sorted by `modified` descending. Not submittable.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Email, Print, Share |
| Sales User | Yes | Yes | Yes | Yes | Email, Print, Share |

> **Note:** Only System Manager and Sales User have access. No eTIMS role or Purchase role is granted.

## Controller behaviour

**Search Purchases** → `trnsPurchaseSalesReq()`:

1. Posts `selectTrnsPurchaseSalesList` to KRA with `lastReqDt` = `last_request_date`, using the active TIS device headers.
2. On the result:
   - **Error**: shows KRA's error message.
   - **Empty**: shows "No purchases found for this date range. Try an earlier date."
   - **Data**: calls `process_purchases(saleList)`.
3. `process_purchases` skips any purchase whose `spplrInvcNo` already exists as `supplier_invoice_number`. For each item it calls `eTIMS.map_new_item`, which creates and registers the Item if it is missing, then `assign_purchase_item`. It then inserts an [eTIMS Purchase Invoice](etims-purchase-invoice.md), whose `after_insert` creates the draft ERPNext Purchase Invoice. If an item fails, it logs "eTIMS: Purchase Item Processing failed" and throws.
4. On success it sets `last_search_date_and_time` to now and calls `self.save()` (on an unsaved new form this inserts a record), then shows "Purchase search completed".
5. On `ValidationError` / `DoesNotExistError` it shows "An error occurred on TIS server!" and logs "eTIMS: Purchase Sales Request failed".

The message dialog's title is the result key ("Success" / "Error") and its indicator is always green, even for errors.

> **Unverified:** not exercised (production device). This behaviour comes from the code only. The copyright header reads "Upande Ltd".

## Related

- [KRA purchase pull](../workflows/kra-purchase-pull.md)
- [eTIMS Purchase Invoice](etims-purchase-invoice.md)
- [eTIMS Purchase Register Entry](etims-purchase-register-entry.md) (filled by the scheduled pull instead)
