---
title: eTIMS Stock Register Entry
order: 370
---

# eTIMS Stock Register Entry

`eTIMS Stock Register Entry` holds one KRA stock-register line (SAR number, item, quantity, date) and its reconciliation result against ERPNext. It is used only by `custom_methods/stock_reconciliation_etims.py`, which compares KRA stock movements with the ERPNext Stock Ledger.

![New eTIMS Stock Register Entry form with the Reconciliation section](../images/etims-stock-register-entry-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| SAR Number | `sar_number` | Int | Yes | In list view |
| Item Code | `item_code` | Data | Yes | In list view |
| Item Name | `item_name` | Data | No | In list view |
| Quantity | `quantity` | Float | Yes |  |
| Movement Type | `movement_type` | Data | No | In list view |
| Movement Date | `movement_date` | Date | Yes | In list view |
| Branch | `branch` | Link | No | → Tax Branch Office |
| *Reconciliation* | `section_break_recon` | Section Break | | Layout |
| Match Status | `match_status` | Select | No | Options: Pending / Matched / Variance / Unmatched; Default `Pending`; In list view |
| Reference Type | `matched_reference_type` | Link | No | → DocType |
| Matched Document | `matched_document` | Dynamic Link | No | type from `matched_reference_type` |
| Fetch Date | `fetch_date` | Datetime | No | Read-only |

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | Yes |
| Naming | `hash` (rule: Random) |
| Title field | none |
| Sort | `movement_date` DESC |

Linked DocTypes: `DocType`, `Tax Branch Office`.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Export | Print | Report | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Store Keeper | Yes |  |  |  |  | Yes | Yes | Yes |  |  |
| eTIMS Auditor | Yes |  |  |  |  | Yes | Yes | Yes |  |  |

## Controller behaviour

No controller logic. `stock_reconciliation_etims.py` reads these records and returns `[]` when the DocType does not exist. A search of the app found no code that creates them `[INFERENCE: grep only]`, and the site has none. Treat the DocType as a holding table for a reconciliation feature that is not wired up to a data source.

## Related pages

- [Reconciliation](../administration/reconciliation.md)
- [Stock Movements](../workflows/stock-movements.md)
