---
title: eTIMS Sales Receipt
order: 310
---

# eTIMS Sales Receipt

An **eTIMS Sales Receipt** record is created automatically each time the KRA queue processor successfully submits a Sales Invoice to KRA. It stores the raw fiscal receipt data returned by the KRA `saveTrnsSalesOsdc` endpoint and links back to the originating Sales Invoice. Users do not create these records manually.

## Screenshot

![eTIMS Sales Receipt list view](../images/etims-sales-receipt-01-list.png)

*eTIMS Sales Receipt list. Each row corresponds to one successfully submitted Sales Invoice.*

## Field table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Receipt Number | `receipt_number` | Data | No | Current (sequential) receipt number returned by KRA in `curRcptNo`. Also used as the document name via `autoname: format:{receipt_number}`. |
| Total Receipt Number | `total_receipt_number` | Data | No | Cumulative total receipt count at the control unit at the time of submission (`totRcptNo`). |
| Internal Data | `internal_data` | Data | No | Encrypted internal verification string returned by KRA (`intrlData`). Displayed hyphen-grouped on printed receipts. |
| Receipt Signature | `receipt_signature` | Data | No | Short cryptographic signature for KRA receipt verification (`rcptSign`). Used to construct the QR URL and displayed hyphen-grouped on printed receipts. |
| Control Unit Date Time | `control_unit_date_time` | Datetime | No | Timestamp of the control unit at the moment of fiscal acceptance (parsed from KRA's `sdcDateTime` field in `YYYYMMDDHHMMSS` format). |
| Reference DocType | `reference_doctype` | Link → DocType | No | Always `Sales Invoice` in current usage; default set to `Sales Invoice`. |
| Reference | `reference` | Dynamic Link | No | Name of the Sales Invoice document this receipt was created for. |

## Naming

Documents are auto-named from the `receipt_number` field value (naming rule: `Expression (old style)`, format: `{receipt_number}`). This means the receipt number is the document name. If KRA returns the same receipt number twice (which should not happen under normal operation), the insert will fail with a duplicate-name error.

## Submittable and child-table status

- Not submittable (no submit/cancel workflow).
- Not a child table.

## Permissions

| Role | Read | Write | Create | Delete | Export | Print |
|---|---|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| eTIMS Administrator | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| eTIMS Manager | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| eTIMS Sales Clerk | ✓ | ✓ | ✓ | — | ✓ | ✓ |
| eTIMS Auditor | ✓ | — | — | — | ✓ | ✓ |
| Sales User | ✓ | ✓ | ✓ | — | ✓ | ✓ |

## Controller behaviour

The `etims_sales_receipt.py` controller is empty (no custom methods). All records are created by `create_sales_receipt(data, doc_name)` in `custom_methods/sales_invoice.py` using `insert(ignore_permissions=True)`:

```python
new_rcpt_doc = frappe.new_doc("eTIMS Sales Receipt")
new_rcpt_doc.receipt_number = data.get("curRcptNo")
new_rcpt_doc.total_receipt_number = data.get("totRcptNo")
new_rcpt_doc.internal_data = data.get("intrlData")
new_rcpt_doc.receipt_signature = data.get("rcptSign")
new_rcpt_doc.control_unit_date_time = control_unit_date_time  # parsed datetime
new_rcpt_doc.reference = doc_name  # Sales Invoice name
new_rcpt_doc.insert()
```

There are no validations, workflows, or scheduled tasks that act on this DocType. Sorting defaults to `creation DESC`.

## Relationship to the Sales Invoice

The matching Sales Invoice stores the same fiscal data redundantly in its custom fields (`custom_current_receipt_number`, `custom_receipt_signature`, etc.) for use in print formats without an extra query. The eTIMS Sales Receipt is the canonical separate audit record. The **Reference** field enables a quick link from the receipt back to the source invoice.

## Related pages

- [Sales Invoice Sync](../workflows/sales-invoice-sync.md)
- [Receipts and QR Codes](../workflows/receipts-and-qr-codes.md)
- [Sales Invoice Custom Fields](sales-invoice-custom-fields.md)
- [eTIMS Invoice Queue](etims-invoice-queue.md)
