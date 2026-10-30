---
title: Item Registration
order: 10
---

# Item Registration

## Goal

Every item you sell or move in stock must be registered with KRA before eTIMS accepts an invoice or stock movement for it. Registration sends the item to KRA's `saveItem` endpoint and stores the KRA item code in `custom_item_code` on the Item. You can register one item from its form, or many from the Item list ([Bulk Operations](bulk-operations.md)).

> **Unverified:** the `saveItem` call itself was not exercised. On the documentation site the only active TIS device is in Production mode. The screenshots show the validation that runs before the call, and an item that was already registered.

## Prerequisites

- An [eTIMS Branch User](../reference/etims-branch-user.md) for your login. `_get_branch_user` looks for a record with `saved = 1` whose `system_user` or `user_id` equals your login. The creator and the last modifier of the Item must both be branch users.
- [eTIMS Item Classification](../reference/etims-item-classification.md) records, loaded with **Search Item Classification** on [eTIMS Item Information](../reference/etims-item-information.md).
- [eTIMS Packing Unit](../reference/etims-packing-unit.md), [eTIMS Quantity Unit](../reference/etims-quantity-unit.md) and [eTIMS Country](../reference/etims-country.md) master data.
- An **Item Tax Template** with its eTIMS tax code, and an **Item Group** with an eTIMS item type code (`custom_etims_item_type_code`). See [Item custom fields](../reference/item-custom-fields.md).

## Steps

1. Go to **Stock → Item** (`/desk/item`) and open or create the item.

   ![Item list filtered to the sandbox item DOCS-StockItems-Widget](../images/item-registration-01-item-list.png)

2. On the **Details** tab, set **Default Quantity Unit**, **Default Packing Unit** and **Country of Origin**. Tick **Is Import Item** only for customs imports ([Import Items](import-items.md)).

   ![Details tab of a registered item with the eTIMS fields](../images/item-registration-02-details-etims-fields.png)

3. On the **eTIMS Information** tab, set **Item Classification Code** and **Default Unit Price**. Set the item's tax template in the **Taxes** table.
4. Tick **Update Item To TIMS** and click **Save**. The field is shown only while the item is not yet registered (`custom_registered_in_tims != 1`).

   ![Sandbox item with Update Item To TIMS ticked, not yet saved](../images/item-registration-03-update-item-to-tims.png)

5. The `before_save` hook `item.autofill_tims_info` fills the eTIMS fields and registers the item. If your login is not a branch user, the save stops:

   ![Error dialog: Creator 'docs-bot@coale.tech' is not a registered eTIMS Branch User](../images/item-registration-04-branch-user-error.png)

   The full validation (`validate_item_for_etims`) reports every problem at once:

   ![Item cannot be registered in eTIMS dialog listing missing creator, modifier, classification code, default unit price and tax template](../images/item-registration-05-register-validation.png)

6. When the item is valid and KRA accepts it, you see "Item registered successfully" and the form reloads. **Registered In eTIMS** is ticked and the **eTIMS Information** tab shows the KRA item code:

   ![eTIMS Information tab of a registered item with code KE0OUU0000001 and Registered In eTIMS ticked](../images/item-registration-06-etims-tab-populated.png)

   The **Register Item** button on the same tab sends the item again with the current values.

## What happens in the background

- **Item code.** The code is the origin country code, plus the Item Group's `custom_etims_item_type_code`, plus the packing unit `etims_code`, plus the quantity unit `etims_code`, plus a 7-digit sequence. The sequence is the highest last-7-digits of existing codes longer than 10 characters, plus one; it starts at `0000001`. Example: `KE` + `0` + `OU` + `U` + `0000001` = `KE0OUU0000001`.
- **Registration and modifier fields.** `custom_registration_id` and `custom_modifier_id` get the branch user's `kra_user_id`; `custom_registration_name` and `custom_modifier_name` get its `user_name`. The name fields also fetch `full_name` from the linked User. The ID fields are Links to User, so a `kra_user_id` that is not a User name fails link validation.
- **Pre-flight.** `eTIMS.itemSaveReq` refuses to post when required values are empty: "Cannot register item — the following fields are empty:" followed by a bullet list, or "Missing Item Classification Code!".
- **Payload.** It is posted to `saveItem`. `itemTyCd` is forced to `2` unless it is `1`, `2` or `3`. `regrId` and `modrId` are cut to 20 characters.
- **Result.** On success `custom_registered_in_tims = 1`. On failure the error is logged as "eTIMS saveItem failed for {item}" (see [Error Logging](../administration/error-logging.md)).
- **Import items.** For an item with **Is Import Item** ticked, the **Update Item** button in the collapsible **Item Information** section of the **Import Item Information** tab posts `updateImportItem`; see [Import Items](import-items.md). For any other item the button is hidden. Its handler would fail in the browser anyway (`Object.keys(undefined)`), because the server returns nothing for non-import items.
- **Pulling items back.** **Request Items** on [eTIMS Item Information](../reference/etims-item-information.md) posts `selectItemList` and creates any missing ERPNext Items.

## Verification

- **Registered In eTIMS** is ticked, and **Item Code** on the eTIMS tab has a value in the format above.
- **Update Item To TIMS** is no longer shown.
- No new "eTIMS saveItem failed" entry appears in **Error Log**.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| Creator '{user}' is not a registered eTIMS Branch User. / Modifier ... | No saved eTIMS Branch User for the item's owner or last modifier | Register the user ([Branches](../getting-started/branches.md)) |
| Item Classification Code is required. | Classification empty | Load classifications, then pick one |
| Default Packing Unit is required. / Default Quantity Unit is required. / Country of Origin is required. | Details-tab fields empty | Fill them |
| Default Unit Price is required. | Price empty or 0 | Set it on the eTIMS tab |
| Tax Template is required. | No row in **Taxes** | Add the item tax template |
| Item code '{0}' is already used by item '{1}'. | Duplicate eTIMS code | Correct the code on one item |
| Item is already registered in eTIMS. | Registered flag already set | Use **Register Item** to resend |
| Cannot register item — the following fields are empty | Pre-flight in `itemSaveReq` | Fill the listed fields |

## Related pages

- [Bulk Operations](bulk-operations.md)
- [Item custom fields](../reference/item-custom-fields.md)
- [eTIMS Item Information](../reference/etims-item-information.md)
- [eTIMS Settings](../getting-started/etims-settings.md)
