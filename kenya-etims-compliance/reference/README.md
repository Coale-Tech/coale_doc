---
title: Reference
order: 40
---

# Reference

One page per DocType of the app, plus pages for the custom fields the app adds to standard ERPNext DocTypes. Each DocType page lists every field, the naming rule, the permission rows and what the controller does. Pages are listed alphabetically.

| Page | Description |
|---|---|
| [BOM custom fields](bom-custom-fields.md) | The app adds an eTIMS item code, a sync flag and a **Save Item Composition** button to **BOM**, and an eTIMS item code and sync flag to each **BOM Item** row. |
| [Error Logging](error-logging.md) | App error log DocType. |
| [eTIMS BOM Item](etims-bom-item.md) | `eTIMS BOM Item` is a child table intended for item-composition lines (component item, eTIMS code, quantity, parent BOM). |
| [eTIMS Branch Information](etims-branch-information.md) | Search sheet that pulls the branch list for a PIN from KRA. |
| [eTIMS Branch Item](etims-branch-item.md) | `eTIMS Branch Item` is the child table behind the **Branch Details** table (`branch_details_tab`) on eTIMS Branch Information. |
| [eTIMS Branch User](etims-branch-user.md) | `eTIMS Branch User` holds one KRA branch user and links it to a Frappe login. |
| [eTIMS Code Classification](etims-code-classification.md) | `eTIMS Code Classification` stores the top-level groupings of KRA lookup codes. |
| [eTIMS Code Classification Item](etims-code-classification-item.md) | `eTIMS Code Classification Item` is a child table DocType that holds the individual code entries within an eTIMS Code Classification record. |
| [eTIMS Code Information](etims-code-information.md) | Search form with three buttons that pull KRA codes, customers and notices into ERPNext. |
| [eTIMS Compliance Score](etims-compliance-score.md) | Stored compliance score results. |
| [eTIMS Country](etims-country.md) | `eTIMS Country` is a lookup table that stores KRA's country codes. |
| [eTIMS Credit Note Reason](etims-credit-note-reason.md) | **eTIMS Credit Note Reason** is a fixture-loaded lookup table of KRA-mandated reason codes for credit notes (returns). |
| [eTIMS Customer](etims-customer.md) | Child table behind the **Customer Details** table (`customer_details`) on eTIMS Code Information. |
| [eTIMS Import Item](etims-import-item.md) | `eTIMS Import Item` stores one customs import line that KRA returns from `selectImportItemList`, keyed by task code. |
| [eTIMS Import Item Information](etims-import-item-information.md) | `eTIMS Import Item Information` is the **Data Search** form that pulls import items declared to customs under your PIN from KRA (`selectImportItemList`). |
| [eTIMS Insurance](etims-insurance.md) | Registers a branch insurance (insurer code, name and premium rate) with KRA through the `saveBhfInsurance` endpoint. |
| [eTIMS Invoice Queue](etims-invoice-queue.md) | The **eTIMS Invoice Queue** is the persistence layer for asynchronous KRA submissions. |
| [eTIMS Item Classification](etims-item-classification.md) | KRA's item classification codes (`itemClsCd`). |
| [eTIMS Item Information](etims-item-information.md) | Data Search form for KRA item classification and item lookups. |
| [eTIMS Notice](etims-notice.md) | KRA notices fetched by the notice search. |
| [eTIMS Notice Item](etims-notice-item.md) | Child table of eTIMS Notice. |
| [eTIMS Packing Unit](etims-packing-unit.md) | KRA packing unit codes (class "Packing Unit" in KRA's code list). |
| [eTIMS Purchase Information](etims-purchase-information.md) | **eTIMS Purchase Information** is a single-record DocType that acts as the control panel for the KRA purchase pull. |
| [eTIMS Purchase Invoice](etims-purchase-invoice.md) | The **eTIMS Purchase Invoice** DocType stores raw purchase transaction data retrieved from the KRA eTIMS API (via `selectTrnsPurchaseSalesList` or `selectPurchaseTrnsInfoReq`). |
| [eTIMS Purchase Item](etims-purchase-item.md) | **eTIMS Purchase Item** is a child table DocType that holds the individual line items of an eTIMS Purchase Invoice. |
| [eTIMS Purchase Order Tracking](etims-purchase-order-tracking.md) | **eTIMS Purchase Order Tracking** is a local audit record that links an ERPNext Purchase Order to its downstream Purchase Invoice, KRA verification result, and Payment Entry. |
| [eTIMS Purchase Register Entry](etims-purchase-register-entry.md) | The **eTIMS Purchase Register Entry** DocType is the app's local copy of a single invoice record from KRA's purchase sales list (`selectTrnsPurchaseSalesList`). |
| [eTIMS Quantity Unit](etims-quantity-unit.md) | KRA quantity unit codes (class "Quantity Unit" in KRA's code list). |
| [eTIMS Reconciliation Log](etims-reconciliation-log.md) | Results of reconciliation runs. |
| [eTIMS Registered Items](etims-registered-items.md) | `eTIMS Registered Items` is the child table **Registered Items** on eTIMS Item Information. |
| [eTIMS Sales Receipt](etims-sales-receipt.md) | An **eTIMS Sales Receipt** record is created automatically each time the KRA queue processor successfully submits a Sales Invoice to KRA. |
| [eTIMS Settings](etims-settings.md) | The app's site-wide configuration. |
| [eTIMS Stock Information](etims-stock-information.md) | `eTIMS Stock Information` is the **Data Search** form for stock. |
| [eTIMS Stock Item](etims-stock-item.md) | Child table **Items** on eTIMS Stock Information. |
| [eTIMS Stock Movement](etims-stock-movement.md) | One stock movement as KRA recorded it. |
| [eTIMS Stock Movement Item](etims-stock-movement-item.md) | `eTIMS Stock Movement Item` is the child table **Stock Movement Items** on eTIMS Stock Movement. |
| [eTIMS Stock Register Entry](etims-stock-register-entry.md) | `eTIMS Stock Register Entry` holds one KRA stock-register line (SAR number, item, quantity, date) and its reconciliation result against ERPNext. |
| [eTIMS Stock Release Number](etims-stock-release-number.md) | `eTIMS Stock Release Number` records each stored-and-released (SAR) number the app allocates per tax branch. |
| [Item custom fields](item-custom-fields.md) | The app adds an **eTIMS Information** tab and an **Import Item Information** tab to **Item**, plus a few fields on the **Details** tab. |
| [Purchase Invoice custom fields](purchase-invoice-custom-fields.md) | The app adds 33 fields to the ERPNext **Purchase Invoice** and 3 to its child table **Purchase Invoice Item**. |
| [Sales Invoice — eTIMS Custom Fields](sales-invoice-custom-fields.md) | The `kenya_etims_compliance` app adds custom fields to the stock ERPNext **Sales Invoice** DocType. |
| [Stock Entry custom fields](stock-entry-custom-fields.md) | The app adds eTIMS flags, branch fields and tax totals to **Stock Entry** and **Stock Entry Detail**, and the **Tax Branch Office** link to **Warehouse** that the branch fields fetch from. |
| [Supplier custom fields](supplier-custom-fields.md) | The app adds 10 fields to the ERPNext **Supplier**. |
| [Tax Branch Office](tax-branch-office.md) | A KRA branch ID (`bhfId`, for example `00` for the head office) as a record. |
| [TIS Communication Key](tis-communication-key.md) | A copy of each branch's communication key (`cmcKey`), written when a device is initialised. |
| [TIS Device Initialization](tis-device-initialization.md) | One record per branch device: PIN, branch, serial number, API mode and KRA credentials. |
