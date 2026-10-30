---
title: Item Search and Barcode Scanning
order: 20
---

Coale POS provides three ways to add items to the cart: typed search, a USB/Bluetooth hardware barcode scanner, and a built-in camera scanner. All three flow through the same `BarcodeScanner.vue` component mounted in the products section of the Retail POS screen.

![Search bar showing DOCS- query with results](../images/item-search-01-typed-search.png)

## Prerequisites

- A POS Session must be open.
- For camera scanning: the device must have a camera and the browser must have permission to access it. Toggle `enable_camera_scanner` in [Coale POS Settings](../reference/coale-pos-settings.md) to show the camera button.

---

## Typed search

1. Click the search field (`data-pos="search-input"`) or start typing — it is auto-focused on page load.
2. Type part of the item code, item name, or barcode. Results update after a **150 ms debounce** with a server-side call to `coale_pos.api.pos.get_pos_items` (the `search` parameter).
3. Click **Search** (or press **Enter** with a hardware scanner) to force an immediate search.
4. Click any row in the results to add one unit to the cart.

Clearing the field (deleting all text) immediately resets the results to the full item list without hitting the server.

![Filters panel open alongside search results](../images/item-search-02-filters.png)

### Filters panel

Click **Filters** to expand the filter panel inside `POSListView.vue`. Available filters:

| Filter | Fieldtype | Effect |
|--------|-----------|--------|
| Min price | Number | Hides items priced below this value |
| Max price | Number | Hides items priced above this value |
| Category | Select | Limits to one item group (in addition to the chip row) |
| Availability | Select | `All Items` / `In Stock` / `Out of Stock` |

Filters apply client-side on the loaded item list. Click **Apply** to refresh with the active filters, **Clear** to reset them.

---

## Hardware barcode scanner

USB HID and Bluetooth scanners present as a keyboard device. The component distinguishes scanner input from human typing using `classifyKeystroke` (`/src/utils/inputClassifier.js`):

- **Scanner burst**: a long run of keystrokes faster than the debounce interval (50 ms default). When a burst is detected the component waits 100 ms and then emits `scan` with the full barcode string, clearing the field.
- **Human typing**: slower keystroke intervals that do not exceed the burst threshold trigger the 150 ms debounce search path.

On detecting a scan, the component calls `handleBarcodeScan` in `Retail.vue`, which calls `coale_pos.api.pos.get_items_by_barcode`. The API resolves the barcode to an item (matching `Item Barcode.barcode` or the item's `barcode` custom field) and adds it directly to the cart. If the barcode matches more than one item the user is prompted to select.

**Tip**: Most scanners end their transmission with a carriage return (Enter). The `@keyup.enter` handler on the input field fires `handleScan()`, which also emits the `scan` event — so scanners with or without CR suffixes both work.

---

## Camera scanner

Click the **Camera (📷)** button to open the camera scanner overlay.

![Camera scanner overlay](../images/item-search-03-camera-scanner.png)

The overlay uses `Html5Qrcode` from the `html5-qrcode` library. Supported barcode formats:

| Format | Common use |
|--------|-----------|
| EAN-13 | Retail grocery and consumer goods |
| EAN-8 | Small packaging |
| CODE-128 | Logistics and industrial |
| CODE-39 | Alphanumeric codes |
| UPC-A | North American retail |
| UPC-E | Compressed UPC |
| QR Code | Digital payments, URLs |

The scanner runs at 10 frames/second with a 250 × 150 px decode zone. When a code is detected:
1. The overlay shows **Last scanned: `<code>`** in a green banner.
2. The component emits `scan` with `{ code, source: 'camera' }`.
3. The overlay stays open so multiple items can be scanned in sequence.
4. Click **×** to close the overlay.

Scanning the same code twice quickly adds the item twice; there is no duplicate-scan guard.

---

## Serial and batch selection

When an item is serialised (`has_serial_no = 1`) or batch-tracked (`has_batch_no = 1`), adding it to the cart opens the `SerialBatchSelector.vue` dialog.

**Serial items**:
1. Enter or scan a serial number.
2. The POS validates that the serial exists in the active warehouse and is not already sold.
3. Confirm — the serial number is stored on the cart item and passed to the Sales Invoice.

**Batch items**:
1. Select or type a batch number from the dropdown (fetched via `coale_pos.api.serial_batch.get_available_batches`).
2. Confirm quantity (cannot exceed the batch's available stock in the warehouse).
3. The batch number is stored on the cart item.

If the serial/batch dialog is cancelled the item is not added to the cart.

---

## Barcode field on Item

Each item can carry one or more barcodes via the `Item Barcode` child table on the Item DocType (`coale_pos.api.item_barcode`). The POS resolves a scanned code by querying:

1. `Item Barcode.barcode` (exact match).
2. `Item.custom_barcode` (if the field exists).
3. `Item.custom_barcode_2` (fallback).

The barcode resolution is done server-side; the result carries the `item_code`, `uom`, and `conversion_factor` so unit conversion (see below) is applied immediately.

---

## Unit of measure (UOM) conversion

If a barcode is linked to a non-stock UOM (e.g. a "Case" barcode for an item normally sold by "Each"), the `conversion_factor` from `Item UOM` is applied:

```
cart_qty = scanned_qty × conversion_factor
```

The rate displayed in the cart is the per-stock-UOM rate. The cart item carries both the original `uom` (from the barcode) and the `stock_qty` used for inventory deduction. Camera-scanned barcodes follow the same code path as hardware-scanner barcodes (`handleBarcodeScan` in `Retail.vue` → `coale_pos.api.pos.get_items_by_barcode`), so UOM conversion applies identically to both input methods.

---

## Background behaviour

- `handleSearch(term)` in `Retail.vue` is debounced (300 ms in `loadItemsSearch`) and calls `get_pos_items` with `search: term`.
- `handleBarcodeScan({ code })` calls `coale_pos.api.pos.add_item_to_cart` or the barcode-lookup endpoint and appends the resolved item to `posStore.cartItems`.
- When offline, typed search queries `dbHelpers.getItems({ search: term })` (IndexedDB full-text, limited coverage).

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| "Item not found for barcode" | Barcode not in the Item Barcode table | Add the barcode to the item in Desk → Item |
| Camera scanner button not shown | `enable_camera_scanner = false` in settings | Enable in [Coale POS Settings](../reference/coale-pos-settings.md) |
| Camera permission denied | Browser blocked camera access | Grant camera permission in the browser site settings |
| Scanner adds items twice | Scanner sends two scan events (e.g. CR + keyup) | Reduce scanner speed or disable "suffix" on the scanner device |

---

## Related pages

- [Selling at the Counter](selling-at-the-counter.md)
- [Coale POS Settings](../reference/coale-pos-settings.md)
