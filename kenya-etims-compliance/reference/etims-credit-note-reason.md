---
title: eTIMS Credit Note Reason
order: 120
---

# eTIMS Credit Note Reason

**eTIMS Credit Note Reason** is a fixture-loaded lookup table of KRA-mandated reason codes for credit notes (returns). The codes are required by the KRA eTIMS specification whenever a reverse-invoice (`rcptTyCd = R`) is submitted. Users select a reason code on the Sales Invoice before submitting a credit note.

## Screenshot

![eTIMS Credit Note Reason list view](../images/etims-credit-note-reason-01-list.png)

*eTIMS Credit Note Reason list showing the nine pre-loaded KRA codes.*

## Field table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Code | `code` | Data | Yes | Two-digit KRA reason code (e.g. `01`, `06`). Used as the document name and as the `rfdRsnCd` value in the KRA payload. Must be unique. |
| Description | `description` | Data | Yes | Human-readable description of the reason (e.g. `Missing Quantity`). |
| Applies To | `applies_to` | Select | No | Which transaction type can use this reason: `Sales`, `Purchase`, or `Both`. Default: `Both`. Used to filter the reason code dropdown on Sales Invoice vs Purchase Invoice forms. |

## Naming

Documents are named by the `code` field (naming rule: `By fieldname`). Rename is disabled (`allow_rename: 0`) — KRA codes are fixed and must not change.

## Pre-loaded reasons

The following nine records ship as fixtures and are loaded during `bench migrate`:

| Code | Description | Applies to |
|---|---|---|
| `01` | Missing Quantity | Both |
| `02` | Damaged Goods | Both |
| `03` | Overcharge | Both |
| `04` | Wrong Information | Both |
| `05` | Raw Material Shortage | Purchase |
| `06` | Change of Mind | Sales |
| `07` | Product Recall | Both |
| `08` | Late Delivery | Both |
| `09` | Other | Both |

> **Note:** The Sales Invoice `custom_credit_note_reason_code` field currently lists codes `01–04` and `06` in its Select options. If you need codes `07`, `08`, or `09`, edit the custom field options on the Sales Invoice. The fixture data for all nine codes is correctly installed.

## Submittable and child-table status

- Not submittable.
- Not a child table.
- Track changes: enabled.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| eTIMS Administrator | ✓ | ✓ | — | — |
| eTIMS Auditor | ✓ | — | — | — |

## Controller behaviour

The controller (`etims_credit_note_reason.py`) is empty — no custom hooks. All records are managed through fixtures in `fixtures/etims_credit_note_reason.json`. Do not manually delete or rename these records; they are referenced by KRA payload builds.

## How it is used

On a Sales Invoice with **Is Return (Credit Note)** ticked, the `custom_credit_note_reason_code` Select field appears. Its value is passed directly to the KRA payload as `rfdRsnCd` in `build_sales_payload`. There is no backend validation that the code matches a record in this table — the Select options list must be kept in sync with the fixture data.

## Adding custom codes

KRA does not currently support custom reason codes. Do not add records beyond the nine shipped codes unless KRA updates its specification.

## Related pages

- [Credit Notes and Returns](../workflows/credit-notes-and-returns.md)
- [Sales Invoice Custom Fields](sales-invoice-custom-fields.md)
