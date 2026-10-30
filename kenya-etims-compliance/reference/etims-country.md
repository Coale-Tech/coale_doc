---
title: eTIMS Country
order: 110
---

# eTIMS Country

`eTIMS Country` is a lookup table that stores KRA's country codes. These codes are used in eTIMS transactions that reference a country of origin or export destination (for example, import items and customs-related fields).

The records are fetched from KRA via the `selectCodeList` API and are populated automatically during setup. You should not need to add records manually.

![eTIMS Country list](../images/etims-country-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | Yes |
| Naming | Expression: `{country_name}` |
| Allow Rename | Yes |
| Editable Grid | Yes |

## Fields

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Country Name | `country_name` | Data | Full country name, e.g. `KENYA`, `UNITED STATES`. Also used as the document name. |
| Code Name | `code_name` | Data | The KRA-assigned two-letter country code, e.g. `KE`, `US`. |

Both fields appear in list view.

## Permissions

| Role | Read | Write | Create | Delete | Export | Report |
|---|---|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sales User | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Related pages

- [eTIMS Code Information](etims-code-information.md) — search form that fetches codes from KRA
- [eTIMS Code Classification](etims-code-classification.md) — parent classification for country codes
