---
title: BOM Sync
order: 50
---

# BOM Sync

## Goal

KRA keeps an item composition for manufactured or bundled items: which registered component items, and how many, make up one finished item. The app sends the components of a **BOM** to KRA's `saveItemComposition` endpoint, one call per component.

> **Unverified:** the KRA call was not exercised. The documentation site's only active TIS device is in Production mode. The error shown below comes from the check that runs before any call.

## Prerequisites

- The finished item and every component item are [registered](item-registration.md), so each has `custom_item_code`.
- The BOM is **Is Active** and **Is Default**.

## Steps

1. Go to **Manufacturing → BOM** (`/desk/bom`) and create the BOM. **eTIMS Item Code** (next to **Item to Manufacture**) and each row's eTIMS item code are fetched from the items' `custom_item_code`.

   ![BOM form showing Item to Manufacture and the eTIMS Item Code field](../images/bom-sync-01-bom-form.png)

2. Save the BOM, and submit it if you use submitted BOMs.
3. Expand **Cost Allocation / Process Loss** and click **Save Item Composition**. The button stays clickable on a submitted BOM.

   ![Cost Allocation / Process Loss section with Updated to eTIMS and Save Item Composition](../images/bom-sync-02-bom-etims-section-submitted.png)

4. If the finished item is not registered, you see:

   ![Message dialog: eTIMS item code is missing!](../images/bom-sync-03-item-code-missing.png)

   The screenshot is from the sandbox BOM `BOM-DOCS-StockItems-Widget-001`, whose item is not registered.

## What happens in the background

`bom.js` calls `kenya_etims_compliance.custom_methods.bom.itemSaveComposition(doc_name)`. If **Updated to eTIMS** is already ticked, it shows "BOM Is Already Registered!" instead.

1. `get_bom_items` throws "eTIMS item code is missing!" when the BOM has no `custom_etims_item_code`.
2. Only if the BOM is active **and** default, it builds one payload per row whose `custom_updated_in_etims` is not set:

   | Payload key | Value |
   |---|---|
   | `itemCd` | the BOM's eTIMS item code |
   | `cpstItemCd` | the row's eTIMS item code |
   | `cpstQty` | the row's `qty` |
   | `regrNm` / `regrId` | the row owner, which is a user email rather than a KRA user ID |

   A row without an eTIMS code throws "Item {item} missing etims item code.". If the BOM is not active and default, nothing is sent.
3. `post_item_compostion` posts each payload. A KRA error is thrown; a network error is logged ("Item Save Composition") and thrown as "eTIMS Item Composition Error: ...". On success it sets the row's **Updated in eTIMS**, saves the BOM, and shows KRA's message or "Item composition saved successfully.".
4. `check_if_all_items_sent` ticks **Updated to eTIMS** on the BOM when every row is sent.

On a **submitted** BOM, steps 3 and 4 save fields that are not *allow on submit*. `[INFERENCE]`: Frappe then raises an update-after-submit error once KRA has accepted the row. If that happens, run the sync on the draft BOM before submitting it.

## Verification

Every BOM Item row has **Updated in eTIMS** ticked, and the BOM has **Updated to eTIMS** ticked.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| eTIMS item code is missing! | Finished item not registered | [Register the item](item-registration.md), then re-select it on the BOM |
| Item {item} missing etims item code. | A component is not registered | Register the component |
| BOM Is Already Registered! | **Updated to eTIMS** already ticked | Clear it to resend |
| Nothing happens | BOM is not both active and default | Tick **Is Active** and **Is Default** |

## Related pages

- [BOM custom fields](../reference/bom-custom-fields.md)
- [eTIMS BOM Item](../reference/etims-bom-item.md): an unused child table, not part of this flow
