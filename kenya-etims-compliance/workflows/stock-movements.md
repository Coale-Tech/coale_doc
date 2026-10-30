---
title: Stock Movements
order: 20
---

# Stock Movements

## Goal

Report stock that enters or moves between branches to KRA. When you submit a **Stock Entry** with **Send Stock Info to eTIMS** ticked, the app:

- posts a stock in/out message (`insertStockIO`) for the branch, with a new stored-and-released (SAR) number
- updates KRA's stock master (`saveStockMaster`) with the branch's on-hand quantity

You can also pull back the movements KRA has recorded, through [eTIMS Stock Information](../reference/etims-stock-information.md).

> **Unverified:** submitting a Stock Entry with eTIMS enabled was not exercised. The documentation site's only active TIS device is in Production mode. Everything below about KRA calls comes from `custom_methods/stock.py` and `custom_methods/bin_stock_entry.py`.

## Prerequisites

- Every item on the entry is [registered](item-registration.md) and has `custom_item_code`, a classification and packing/quantity unit codes. Disabled items fail with "Item {item} not found or is disabled".
- The target (and, for transfers, the source) warehouse has a **Tax Branch Office** (Warehouse custom field), so the branch fields on the Stock Entry are fetched.
- For tax amounts: each item has a taxation type code, and an **Account** of type **Tax** has the same `custom_tax_code` and a tax rate.

## Steps: Material Receipt

1. Go to **Stock → Stock Entry** (`/desk/stock-entry`) and click **+ Add Stock Entry**.

   ![Stock Entry list with submitted Material Receipts](../images/stock-movements-01-stock-entry-list.png)

2. Set **Stock Entry Type** to **Material Receipt**. Tick **Send Stock Info to eTIMS**. Tick **Is Import Stock** only for cleared customs imports; that sends SAR type `01` instead of `06`, and shows **Task Code**.

   ![New Material Receipt with Send Stock Info to eTIMS ticked and the Task Code field](../images/stock-movements-03-new-entry-etims-flags.png)

3. Set **Default Target Warehouse**. **Target Tax Branch Office** is fetched from that warehouse.

   ![Default Warehouse section with Target Tax Branch Office 00](../images/stock-movements-03b-target-branch.png)

4. Add the items and click **Save**, then **Submit**. After submit, **Updated in eTIMS** shows whether the stock IO call succeeded (synchronous mode only).

   ![Submitted Stock Entry with the eTIMS flags and totals](../images/stock-movements-02-stock-entry-form.png)

## Steps: inter-branch Material Transfer

1. Create a **Material Transfer** whose source and target warehouses have **different** Tax Branch Offices.
2. Tick **Send Stock Info to eTIMS** and **Update Both Branches**.
3. Submit. The app reports SAR type `13` (out) for the source branch and `04` (in) for the target branch.

A transfer inside one branch, or one without **Update Both Branches**, sends no stock IO message. The stock master is still updated for both branches.

## What happens in the background

| Event | Function | Effect |
|---|---|---|
| `before_validate` | `stock.insert_tax_rate_and_amount` | For each row with `custom_tax_code`, it finds the Tax Account with that code. It treats `basic_amount` as **tax-inclusive**: taxable = amount / (1 + rate), tax = amount − taxable. It sets `custom_rate` and `custom_tax_amount`, and the header totals **Total Taxable Amount** and **Total Tax Amount** |
| `before_submit` | `stock.update_stock_to_etims` | Does nothing unless **Send Stock Info to eTIMS** is ticked. Otherwise it builds the stock IO payload and sends it, either directly or through the queue (see below) |
| `on_submit` | `bin_stock_entry.on_submit` | Posts `saveStockMaster` per item. A receipt updates the target branch; a transfer updates both branches. A missing branch throws "Missing Value For Warehouse Id". It shows "eTIMS Master Stock updated for {0} item(s)" and sets `custom_stock_master_updated` on each row |

**Synchronous or queued.** `update_stock_to_etims` reads **Enable Queue** from [eTIMS Settings](../getting-started/etims-settings.md). The code default is on; the documentation site has it off.

- **Queue off.** It calls `stockIOSaveReq`, which posts `insertStockIO`. If KRA returns an error it throws. On a network error it logs "eTIMS Stock Entry Error" and throws. On success it sets **Updated in eTIMS** and shows "Stock entry synced to eTIMS successfully".
- **Queue on.** It adds an `insert_stock_io` job to the [invoice queue](invoice-queue-and-retry.md). A Material Receipt with no **Target Tax Branch Office** is silently skipped.

**Payload.** Header:

- `sarNo`: from `get_next_sar_number`, which also creates an [eTIMS Stock Release Number](../reference/etims-stock-release-number.md)
- `orgSarNo`: 0
- `regTyCd`: `"A"`
- `custBhfId`: `"01"`, which is hard-coded
- `ocrnDt`: the posting date
- `totItemCnt`, `totTaxblAmt`, `totTaxAmt`
- `totAmt`: `total_incoming_value`
- `remark`
- `regrId` / `regrNm` and `modrId` / `modrNm`: the user emails (owner and modified_by)
- `sarTyCd`
- `itemList`

Per item:

- `itemSeq`: the row index
- `itemCd`, `itemClsCd`, `itemNm`, `pkgUnitCd`, `qtyUnitCd`: from the Item
- `pkg` and `qty`: both the row qty
- `prc`: `basic_rate`
- `splyAmt`: `basic_amount`
- `dcRt`, `dcAmt`, `totDcAmt`: 0
- `taxTyCd`: from the tax template
- `taxblAmt`: amount − tax
- `taxAmt`
- `totAmt`

**Stock master quantity.** The quantity is the item's `actual_qty` in the branch's Stores warehouse. `resolve_stores_warehouse` tries, in order:

1. the Stores leaf warehouse linked to the branch
2. the TIS device's `default_stores_warehouse`
3. any Stores leaf warehouse, with the orange notice "Using fallback Stores warehouse ..."

**KRA errors from `saveStockMaster` are not raised.** `save_stock_master` returns them and `on_submit` ignores the return value. So the success message and `custom_stock_master_updated` appear even when KRA rejected the update. Check **Error Log** and KRA's records instead.

## Pulling movements from KRA

1. Go to **eTIMS → Data Search → Stock Information** and create a record.
2. Set **From Date and Time** and click **Search Stock Movement**. New movements become [eTIMS Stock Movement](../reference/etims-stock-movement.md) records, one per SAR number. They do not create ERPNext Stock Entries.

On the documentation site this search reached KRA and got no data back. It then failed with the error below, because `create_stock_mvnt_doc` does not handle an empty result. The same message on your site usually means "no movements since that date".

![Server Error dialog: AttributeError 'NoneType' object has no attribute 'get', from kenya_etims_compliance](../images/stock-movements-07-search-error.png)

## Verification

- **Updated in eTIMS** is ticked on the Stock Entry (queue off), or the queue entry shows **Sent** (queue on).
- A new [eTIMS Stock Release Number](../reference/etims-stock-release-number.md) exists with **Reference** = your Stock Entry.
- Later, **Search Stock Movement** returns the movement with that SAR number.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| Missing Value For Warehouse Id | No Target (or Source) Tax Branch Office | Set **Tax Branch Office** on the warehouse and re-select it |
| Item {item} not found or is disabled | Disabled item on the entry | Enable the item or remove the row |
| KRA error text (thrown on submit) | KRA rejected `insertStockIO` | Read the message; check the item registration and branch. See [Error Codes](../administration/error-codes.md) |
| eTIMS Stock Entry Error: ... | Network error to KRA | Retry; check connectivity and [Device Status](../administration/device-status.md) |
| Error saving Master Stock: ... | Network error or missing record during the stock master update | Retry; check warehouses |
| AttributeError: 'NoneType' object has no attribute 'get' (Search Stock Movement) | KRA returned no movements | Treat as "no data" |

## Related pages

- [Stock Release Numbers](stock-release-numbers.md)
- [Stock Entry custom fields](../reference/stock-entry-custom-fields.md)
- [eTIMS Stock Information](../reference/etims-stock-information.md)
- [Invoice Queue and Retry](invoice-queue-and-retry.md)
