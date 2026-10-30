---
title: Workflows
order: 30
---

# Workflows

Step-by-step guides for every eTIMS business process. Each page covers: goal, prerequisites, numbered steps with exact UI paths, screenshots of key states, background system activity, how to verify success, and common errors and fixes.

## Sales workflows

| Page | Description |
|---|---|
| [Sales Invoice Sync](sales-invoice-sync.md) | How a Sales Invoice gets an eTIMS invoice number, is submitted to KRA in the background, and receives fiscal receipt data. |
| [Credit Notes and Returns](credit-notes-and-returns.md) | Reverse invoicing using ERPNext return invoices; KRA credit note reason codes and partial vs full return handling. |
| [Invoice Queue and Retry](invoice-queue-and-retry.md) | Queue lifecycle states, the 5-minute retry cron, exponential backoff, how failed invoices surface to users, and manual retry. |
| [Receipts and QR Codes](receipts-and-qr-codes.md) | QR code generation, receipt labels (NS/NC/CS/CC/TS/TC/PS), the A4 Kenya Detailed Tax Invoice print format, and the ESC/POS thermal receipt format including raw command structure. |

## Purchase workflows

| Page | Description |
|---|---|
| [Purchase Invoice Sync](purchase-invoice-sync.md) | Submitting ERPNext Purchase Invoices to KRA and matching them against KRA-pulled purchase records. |
| [KRA Purchase Pull](kra-purchase-pull.md) | The 15-minute scheduled pull of pending purchase data from KRA and creation of eTIMS Purchase Register entries. |
| [Supplier PIN Verification](supplier-pin-verification.md) | Weekly automated and on-demand KRA PIN lookup for suppliers; setting the KRA PIN Verified flag. |
| [Supplier Scoring](supplier-scoring.md) | Weekly supplier eTIMS compliance score calculation; Compliant / At Risk / Non-Compliant classification. |
| [Invoice Checker](invoice-checker.md) | KRA invoice-checker API integration; matching ERPNext purchase invoices against KRA records. |
| [Payment Validation](payment-validation.md) | Pre-submit payment validation ensuring payment entries reference eTIMS-registered purchase invoices. |
| [Purchase Orders](purchase-orders.md) | Purchase Order tracking and eTIMS Purchase Order Tracking compliance workflow. |

## Stock and item workflows

| Page | Description |
|---|---|
| [Item Registration](item-registration.md) | Registering ERPNext items with KRA eTIMS; item classification codes; syncing item data. |
| [Stock Movements](stock-movements.md) | Sending stock-in and stock-out movements to KRA from Stock Entries and Sales Invoices with Update Stock enabled. |
| [Stock Release Numbers](stock-release-numbers.md) | Sequential KRA Stock Release Numbers (SRNs); how they are assigned to stock movements. |
| [Import Items](import-items.md) | Fetching KRA import item records and linking them to ERPNext items. |
| [BOM Sync](bom-sync.md) | Syncing ERPNext Bill of Materials to KRA for composite/manufactured items. |
| [Bulk Operations](bulk-operations.md) | Batch re-submission and bulk item classification operations. |
