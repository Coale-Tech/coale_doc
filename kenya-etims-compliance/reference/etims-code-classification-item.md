---
title: eTIMS Code Classification Item
order: 80
---

# eTIMS Code Classification Item

`eTIMS Code Classification Item` is a child table DocType that holds the individual code entries within an [eTIMS Code Classification](etims-code-classification.md) record.

For field details and context, see the parent page: [eTIMS Code Classification](etims-code-classification.md).

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Child Table | Yes (`istable: 1`) |
| Permissions | None (access controlled by parent) |

## Fields

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Code | `code` | Data | The short code value, e.g. `01`, `KE`, `VAT16`. |
| Code Name | `code_name` | Data | Human-readable name for this code entry |
| Code Description | `code_description` | Small Text | Longer description |
| Sort Order | `sort_order` | Data | Display ordering hint from KRA |
| User Define Code 1 | `user_define_code_1` | Data | Custom-use field per KRA spec |
| User Define Code 2 | `user_define_code_2` | Data | Custom-use field per KRA spec |
| User Define Code 3 | `user_define_code_3` | Data | Custom-use field per KRA spec |
| Use Yes or No | `use_yes_or_no` | Data | KRA Yes/No coding flag |

`Code`, `Code Name`, and `Use Yes or No` appear in list view within the parent's child table.
