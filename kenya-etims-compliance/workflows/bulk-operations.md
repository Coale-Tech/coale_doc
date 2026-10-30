---
title: Bulk Operations
order: 60
---

# Bulk Operations

## Goal

Register or re-send many items at once instead of opening each Item. The server functions live in `custom_methods/bulk_operations.py`. The setup wizard and the Item list call them.

> **Unverified:** the bulk calls were not run to completion. They post `saveItem` to KRA, and the documentation site's only active TIS device is in Production mode.

## Prerequisites

The same as [Item Registration](item-registration.md). Both functions require **write** permission on Item.

## Steps: from the Item list

1. Go to **Stock → Item** (`/desk/item`) and tick the items.
2. Open **Actions**:

   ![Item list Actions dropdown with Register in eTIMS and Update Item To TIMS](../images/item-registration-07-list-actions.png)

   - **Register in eTIMS**
     - First validates the selection ("Validating items...").
     - Invalid items produce "{0} of {1} items failed validation", with "Only valid items will be registered.". If none are valid, you see "No valid items".
     - It then registers the valid ones ("Registering {0} items in eTIMS...") and shows **Bulk Registration Complete**: "{0} of {1} items registered successfully. {2} failed.".
   - **Update Item To TIMS**
     - Shows "Updating & registering {0} item(s) in eTIMS...", then **Update Item To TIMS — Complete** with a table explaining why items were skipped.
3. With nothing selected you see "Please select items to register" or "Please select items first".

The list script also defines a primary button "Register {0} Item(s)". It is added only when the page has no primary button, which on the Item list never happens, so it does not appear.

## Steps: from the setup wizard

Step 7 of the [Setup Wizard](../getting-started/setup-wizard.md) calls `step7_bulk_register_items(limit=50)`. It requires **System Manager** or **eTIMS Administrator**. It reports "{0} of {1} items registered. {2} failed.". The link "Skip — I'll register items later" skips the step.

## What happens in the background

| Function | Behaviour |
|---|---|
| `bulk_update_and_register_items(items)` | Per item, it publishes realtime event `etims_bulk_progress` and runs `validate_item_for_etims`; invalid items are skipped and reported. It then opens savepoint `etims_bulk_item`, sets **Update Item To TIMS**, saves (which runs the registration hook), and calls `eTIMS.itemSaveReq`. On failure it rolls back to the savepoint, so one bad item does not undo the others. Returns `{total, success, failed, invalid}` |
| `bulk_register_items(items=None)` | With no list, it takes up to 200 enabled, unregistered items that have a classification. It calls `validate_items_for_etims`, then `eTIMS.itemSaveReq` for each valid item with **no** exception handling, so the first error that is thrown stops the batch. Unlike the single-item buttons, it does not check `can_sync_to_etims`. Returns `total` = items requested and `failed` = failed + invalid |
| `bulk_submit_invoices`, `bulk_verify_purchase_invoices` | Whitelisted but not called from any screen; usable only through the API. See [Sales Invoice Sync](sales-invoice-sync.md) and [Supplier PIN Verification](supplier-pin-verification.md) |

No screen listens for `etims_bulk_progress`, so you see the freeze message rather than a progress bar.

## Verification

Filter the Item list on **Registered In eTIMS** = Yes and compare the count with the dialog totals.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| {0} of {1} items failed validation | Missing classification, units, price, tax template or branch user | Open each item; see [Item Registration](item-registration.md) |
| A single KRA error stops the whole run (wizard / `bulk_register_items`) | No per-item error handling | Fix the item and rerun; registered items are skipped next time |
| No valid items | Every selected item failed validation | Fix the items first |

## Related pages

- [Item Registration](item-registration.md)
- [Setup Wizard](../getting-started/setup-wizard.md)
- [Item custom fields](../reference/item-custom-fields.md)
