---
title: Import Items
order: 150
---

## Goal

Goods you import are declared to customs, and KRA makes each declared line available to your PIN as an import item with a **task code**. This workflow:

1. pulls those lines into ERPNext
2. creates or updates the matching **Item** and a draft **Material Receipt**
3. reports back to KRA whether you accept the import item (`updateImportItem`)

> **Unverified:** only the search was run on the documentation site (screenshot below). It returned no data. The update call, the daily job and stock entry creation from real KRA data were not exercised, because the site's only active TIS device is in Production mode.

## Prerequisites

- A **Stores** warehouse linked to your branch, and a default **Tax Branch Office** User Permission for your login. The receipt goes to that warehouse.
- [eTIMS Country](../reference/etims-country.md) records, used to map origin country codes.

## Steps

1. Go to **eTIMS → Data Search → Import Item Information** (`/desk/etims-import-item-information/new`). Set **Data From Date** and click **Search Import Item**.

   ![New eTIMS Import Item Information form](../images/etims-import-item-information-01-form.png)

   With no new lines, KRA returns an empty result and you see:

   ![Success dialog: No import items found for this date range. Try an earlier date.](../images/import-items-02-search-result.png)

2. For each KRA line, `process_item_information` does the following.
   - **New task code**, through `map_import_item`. It creates or updates the ERPNext **Item** whose `item_code` is KRA's `itemNm`:
     - item group **All Item Groups**, UOM `Nos`, **Is Import Item** ticked
     - valuation rate = invoice amount ÷ quantity × exchange rate
     - task code, HS code, and declaration date (parsed as `DDMMYYYY`)
     - country of origin
     - status mapped `1`–`4` to **Unsent / Waiting / Approved / Cancelled**

     It then inserts an [eTIMS Import Item](../reference/etims-import-item.md) and creates or updates a price list entry.
   - **Existing task code.** `update_import_item_entry` updates the record.
   - **Field mapping.** KRA's `spplrNm` → **Supplier Name**, `agntNm` → **Agent Name**.
3. Inserting an eTIMS Import Item runs `after_insert`, which creates a **draft Material Receipt** with **Is Import Stock** and **Task Code** set, into your branch's Stores warehouse, and links it. Open it from **eTIMS → Transactions → Import Items**, review, and submit it. Submitting reports SAR type `01` ([Stock Movements](stock-movements.md)).
4. Open the Item. On the **Import Item Information** tab check **Task Code**, **Declaration Date**, **HS Code** and **Import Item Status Code**; these are mandatory for import items. Add a **Remark** if needed.

   ![Import Item Information tab with Is Import Item ticked and the mandatory import fields](../images/import-items-04-item-import-tab.png)

5. Expand the collapsible **Item Information** section and click **Update Item**. This posts `updateImportItem` with:
   - `taskCd`
   - `dclDe` (`YYYYMMDD`)
   - `itemSeq` = 1
   - `hsCd`, `itemClsCd`, `itemCd`
   - `imptItemSttsCd`: Unsent = 1, Waiting = 2, Approved = 3, anything else = 4
   - `remark`
   - `modrId` / `modrNm` = the last modifier

## Daily job

The scheduler runs `tasks.fetch_import_items` daily, which calls `import_workflow.fetch_and_process_imports` (see [Scheduled Jobs](../administration/scheduled-jobs.md)). It differs from the button:

- `lastReqDt` is hard-coded to `20260101000000`.
- It skips task codes that already exist and inserts new records with `ignore_permissions`.
- It maps `agntNm` (the agent) into **Supplier Name**, and reads `imptItemSttsCd`. The button reads `imptItemsttsCd`.
- It writes KRA's raw `itemNm` into **Item Name**, which is a Link to Item. Unless an Item with that exact code exists, the insert fails link validation `[INFERENCE]`.
- For each import, `_create_stock_entry` builds a draft Material Receipt into the TIS device's `default_stores_warehouse`. The import record's own `after_insert` also creates one, so you can end up with two drafts for the same task code `[INFERENCE]`.

`import_workflow.process_import_item(import_item_name)` is whitelisted and links a local item to an import record. It matches the item by HS code first, then by name. Its messages:

- "Stock Entry already created for this import"
- "Could not match import to a local item. Please link manually."
- "Could not create Stock Entry — check warehouse configuration"

## Field precision (fixed in commit `613c2cc`)

**Package** and **Quantity** on eTIMS Import Item no longer carry `length 5`. Earlier builds created them as `decimal(5,5)` columns, which cannot hold any value of 1 or more: inserting quantity `5` failed with `Out of range value for column 'package'`. Update the app and run `bench migrate`.

Two stock-entry errors are independent of precision:

- With a fractional quantity such as `0.5` the Material Receipt fails with "Quantity (0.5) cannot be a fraction" for UOM `Nos`.
- With no quantity it fails with "Quantity for Item ... cannot be zero".

## Verification

- An eTIMS Import Item exists for the task code, with **Stock Entry Created** ticked and **Stock Entry** linked.
- The Item has **Is Import Item** and the task code.
- After **Update Item**, KRA's status matches **Import Item Status Code**.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| No import items found for this date range. Try an earlier date. | Empty KRA result | Use an earlier date |
| Oops Bad Request! | Exception while processing; see "eTIMS: Search Import Item failed" in Error Log | Read the log |
| eTIMS: Import item stock entry failed (traceback) | No Stores warehouse for your branch, or invalid quantity | Link a Stores warehouse to the branch; see the schema limit above |
| Out of range value for column 'package' / 'quantity' | App is older than commit `613c2cc` (column is `decimal(5,5)`) | Update the app and run `bench migrate`. |

## Related pages

- [eTIMS Import Item](../reference/etims-import-item.md)
- [eTIMS Import Item Information](../reference/etims-import-item-information.md)
- [Item custom fields](../reference/item-custom-fields.md)
- [Stock Movements](stock-movements.md)
