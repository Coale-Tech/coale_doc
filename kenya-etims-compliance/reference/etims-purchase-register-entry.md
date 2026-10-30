---
title: eTIMS Purchase Register Entry
order: 90
---

# eTIMS Purchase Register Entry

## Purpose

An **eTIMS Purchase Register Entry** is one purchase as KRA records it (a header only, with no items). The scheduled job `tasks.fetch_purchase_transactions` writes these entries, and the [reconciliation](../workflows/kra-purchase-pull.md#reconciliation) process matches them against your submitted Purchase Invoices.

Desk URL: `/desk/etims-purchase-register-entry`

![Register entry form (sandbox record created by hand for this page)](../images/etims-purchase-register-entry-01-form.png)

The record in the screenshot was inserted by hand with the dummy PIN `P000000000A`. It does not come from KRA.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Supplier PIN | `supplier_pin` | Data | Yes | KRA `spplrTin`. In list view and standard filter. |
| Supplier Name | `supplier_name` | Data | No | KRA `spplrNm`. Title field. In list view. |
| Supplier | `supplier` | Link (Supplier) | No | Read-only. Filled by `before_save` from the Supplier whose `custom_supplier_pin` equals `supplier_pin`. |
| KRA Invoice Number | `kra_invoice_number` | Int | Yes | KRA `spplrInvcNo`. In list view. |
| Invoice Date | `invoice_date` | Date | Yes | KRA `salesDt`. In list view and filter. |
| Total Amount | `total_amount` | Currency | Yes | KRA `totAmt`. In list view. |
| Tax Amount | `tax_amount` | Currency | No | KRA `totTaxAmt`. |
| Item Count | `item_count` | Int | No | KRA `totItemCnt`. |
| Reconciliation | `section_break_recon` | Section Break | — | Layout. |
| Match Status | `match_status` | Select | No | `Pending` (default), `Matched`, `Matched (Auto-Created)`, `Amount Mismatch`, `Missing Locally`, `Review Required`. In list view and filter. |
| Matched Purchase Invoice | `matched_purchase_invoice` | Link (Purchase Invoice) | No | Read-only. Set by reconciliation. |
| eTIMS Purchase Invoice | `etims_purchase_invoice` | Link (eTIMS Purchase Invoice) | No | Read-only. Description: "Raw KRA purchase data with item details". No code sets it. |
| Variance Amount | `variance_amount` | Currency | No | Read-only. PI `base_grand_total` − `total_amount`. |
| Variance Accepted | `variance_accepted` | Check | No | Tick to accept a mismatch. |
| Variance Reason | `variance_reason` | Small Text | No | Shown when `variance_accepted` is ticked. |
| Accepted By | `accepted_by` | Link (User) | No | Read-only. |
| Accepted On | `accepted_on` | Datetime | No | Read-only. |
| Metadata | `section_break_meta` | Section Break | — | Layout. |
| Fetch Date | `fetch_date` | Datetime | No | Read-only. When the entry was pulled. |
| Branch | `branch` | Link (Tax Branch Office) | No | Used by the reconciliation branch filter. The scheduled pull never sets it. |

`column_break_1` and `column_break_2` are layout-only.

## Naming and structure

- Hash naming (naming rule Random). Title `supplier_name`, shown in links. Sorted by `invoice_date` descending. Track changes is on. Not submittable.
- No unique constraint exists. The scheduled pull avoids duplicates by checking (`supplier_pin`, `kra_invoice_number`) before inserting.
- The form's **Reference** connections (Purchase Invoice, eTIMS Purchase Invoice) use `link_fieldname: name`, so their counts never reflect the actual links.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | All |
| eTIMS Administrator | Yes | Yes | Yes | Yes | All |
| eTIMS Manager | Yes | Yes | No | No | Email, Export, Print, Report |
| eTIMS Auditor | Yes | No | No | No | Export, Print, Report |

## Controller behaviour

`before_save`:

- If `supplier_pin` is set and `supplier` is empty, it links the Supplier whose `custom_supplier_pin` matches. This was verified on the sandbox record shown above.
- If `variance_accepted` is ticked and `accepted_by` is empty, it sets `accepted_by` to the current user and `accepted_on` to now.

Whitelisted `reconciliation.accept_variance(entry_name, reason)` requires write permission on this DocType. It sets `variance_accepted` and `variance_reason` with `db.set_value`, which bypasses `before_save`, so `accepted_by` / `accepted_on` stay empty when you accept through that API.

The statuses `Matched (Auto-Created)` and `Review Required` are never written by any code in the app. The Purchase Invoice-side status `Not in KRA` has no equivalent here.

## Related

- [KRA purchase pull and reconciliation](../workflows/kra-purchase-pull.md)
- [eTIMS Purchase Reconciliation report](../reports/etims-purchase-reconciliation.md)
- [Reconciliation (administration)](../administration/reconciliation.md)
- [Purchase Invoice custom fields](purchase-invoice-custom-fields.md)
