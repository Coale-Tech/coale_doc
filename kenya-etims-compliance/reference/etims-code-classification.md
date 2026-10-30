---
title: eTIMS Code Classification
order: 70
---

# eTIMS Code Classification

`eTIMS Code Classification` stores the top-level groupings of KRA lookup codes. Each classification (e.g. `CS`, `PK`, `QT`, `CC`) represents a category of values used throughout the eTIMS API — such as packaging types, quantity units, country codes, and credit note reasons.

Each `eTIMS Code Classification` record has a child table of [eTIMS Code Classification Items](etims-code-classification-item.md) that list the individual codes within that group.

![eTIMS Code Classification list](../images/etims-code-classification-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | Yes |
| Naming | Expression: `{code_class_name}` |
| Allow Rename | Yes |

## Fields

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Code Class | `code_class` | Data | The short code for the classification group, e.g. `CS` (credit note reason), `PK` (packing type), `QT` (quantity unit). |
| Code Class Name | `code_class_name` | Data | Human-readable name for the group, e.g. `Credit Note Reason`, `Packing Unit`. Also used as the document name. |
| Code Class Description | `code_description` | Small Text | Longer description of what this classification covers. |
| User Define Code 1 | `user_define_code_1` | Data | Custom-use field per KRA spec. Typically unused in the base implementation. |
| User Define Code 2 | `user_define_code_2` | Data | Custom-use field per KRA spec. |
| User Define Code 3 | `user_define_code_3` | Data | Custom-use field per KRA spec. |
| Use Yes or No | `use_yes_or_no` | Data | KRA flag indicating whether this classification uses Yes/No coding. |
| Items | `items` | Table → [eTIMS Code Classification Item](etims-code-classification-item.md) | Child table of individual code entries |

## Permissions

| Role | Read | Write | Create | Delete | Export | Report |
|---|---|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sales User | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## How records are populated

Records are fetched from KRA via the `selectCodeList` API call, which is triggered by:
1. The Setup Wizard Step 5 (Classifications).
2. The **Search Code** button in [eTIMS Code Information](etims-code-information.md).

You should not need to add or edit these records manually. They represent KRA's reference data.

## Related pages

- [eTIMS Code Classification Item](etims-code-classification-item.md) — individual codes within a classification
- [eTIMS Code Information](etims-code-information.md) — search form for fetching codes from KRA
- [eTIMS Packing Unit](etims-packing-unit.md) — packing unit codes (subset of Code Classification)
- [eTIMS Quantity Unit](etims-quantity-unit.md) — quantity unit codes (subset of Code Classification)
