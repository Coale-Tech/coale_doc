---
title: Add Multiple Items
order: 70
---

Add several items to a document in one dialog, with stock per warehouse visible while you choose. This is a feature of the same app, separate from petty cash.

![Select Items dialog](../images/add-multiple-items-01-dialog.png)

## Where it appears

It replaces the native **Add Multiple** grid button on the items table of Quotation, Sales Order, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request and Stock Entry.

## Steps

1. Open the document and choose **Add Multiple**.
2. Search by item code, item name, or free text (code, name and brand). Every word must match.
3. Optionally tick **Item in Stock** or **Zero Stock Only** (they exclude each other).
4. Tick items, or double-click one, and enter quantities.
5. Choose **Add Selected Items**.

## Behaviour

- Selling documents offer only sales items, buying documents only purchase items. Material Request and Stock Entry offer all enabled items. Disabled items and template items (with variants) are never listed.
- One quantity column is shown for each leaf, enabled warehouse of the document's company, read live.
- **Item in Stock** keeps non-stock items such as services, and **Zero Stock Only** drops them.
- Sales Invoice and Delivery Note refuse zero-stock items, according to the repository README.
- The price column shows the price list rate of a plain Item Price row valid today. ERPNext fills the real rate when the row lands in the grid.

## Verify

The selected items appear as rows in the document's items table.
