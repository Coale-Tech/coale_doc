---
title: eTIMS Stock Release Number
order: 380
---

# eTIMS Stock Release Number

`eTIMS Stock Release Number` records each stored-and-released (SAR) number the app allocates per tax branch. `get_next_sar_number` creates one record every time a Sales Invoice, Purchase Invoice or Stock Entry payload is built. The next number is the highest `sr_number` for that branch plus one. Open the list from **eTIMS → Transactions → Stock Release Number**.

![eTIMS Stock Release Number sample record 00-9001 for Stock Entry MAT-STE-2026-00001 with SAR type 06](../images/stock-release-numbers-02-form.png)

The screenshot shows a sample record that was created for this page and then deleted again. Because the next number is always the maximum plus one, a stray high number would shift the sequence for that branch.

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Tax Branch Office | `tax_branch_office` | Link | No | → Tax Branch Office |
| Reference Type | `reference_type` | Link | No | → DocType; In list view |
| Reference | `reference` | Dynamic Link | No | type from `reference_type`; In list view |
| SR Number | `sr_number` | Int | No | In list view |
| Orginal SR Number | `orginal_sr_number` | Int | No | In list view |
| SAR Type | `sar_type` | Select | No | Options: 11 / 02 / 03 / 04 / 06 / 12 / 13; Default `11`; 11: Sales, 02: Purchase, 03: Sales Return (Full), 04: Stock Transfer (In), 06: Material Receipt, 12: Purchase Return, 13: Inter-Branch Transfer (Out) |
| *eTIMS Sync* | `section_break_sync` | Section Break | | Layout |
| Synced to eTIMS | `synced_to_etims` | Check | No | Default `0`; Read-only |
| Sync Date | `sync_date` | Datetime | No | Read-only |
| Sync Status | `sync_status` | Select | No | Options: Pending / Success / Failed; Default `Pending`; Read-only |

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | Yes |
| Naming | `format: {tax_branch_office}-{sr_number}` (rule: Expression (old style)) |
| Title field | none |
| Sort | `modified` DESC |

Linked DocTypes: `DocType`, `Tax Branch Office`.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Export | Print | Report | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Manager | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Store Keeper | Yes | Yes | Yes |  |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Auditor | Yes |  |  |  |  | Yes | Yes | Yes |  |  |
| Sales User | Yes | Yes | Yes |  |  | Yes | Yes | Yes | Yes | Yes |
| Purchase User | Yes | Yes | Yes |  |  | Yes | Yes | Yes | Yes | Yes |
| Stock User | Yes | Yes | Yes |  |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

See [Stock Release Numbers](../workflows/stock-release-numbers.md) for the full behaviour. In summary: the DocType is not submittable, so its `on_submit` sync and the **Sync to eTIMS** button are unreachable, and **Enable Auto Sync** in eTIMS Settings has no effect on it. `get_next_sar_number` locks the branch's rows with `SELECT ... FOR UPDATE` before it inserts the new number. `orginal_sr_number` is taken from the SRN of `return_against` when the document has `custom_original_invoice_number`.

## Related pages

- [Stock Release Numbers](../workflows/stock-release-numbers.md)
- [Stock Movements](../workflows/stock-movements.md)
