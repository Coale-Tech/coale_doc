---
title: Rate Change Audit Trail
order: 890
---

The **Rate Change Audit Trail** report shows all field-level changes made to the payroll settings DocTypes for every country managed by the app. It reads Frappe's built-in `tabVersion` records, so any change saved via the normal Desk UI is automatically captured.

## Who uses it

- Payroll administrators who need an immutable audit log of rate changes (e.g. tax-band updates, pension rate adjustments).
- Compliance teams demonstrating when statutory rate changes were applied.
- Auditors tracing who changed which rates and when.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Country** | Select | — | Optionally filter to one country. Options: Kenya, Uganda, Tanzania, Rwanda, Burundi, Malawi, Zambia, Mozambique, Angola, Nigeria, DRC. "DRC" maps to the full registry key "Congo, The Democratic Republic of the". Leave blank for all countries. |
| **From Date** | Date | — | Start of date range (`v.creation >=`). Defaults to 3 months ago. |
| **To Date** | Date | — | End of date range (`v.creation <=`). Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Country** | `country` | Data | Display label (e.g. "DRC" for DR Congo). |
| **Settings DocType** | `doctype_name` | Data | The settings DocType name (e.g. `Kenya Payroll Settings`). |
| **Field** | `field` | Data | The fieldname that was changed. |
| **Old Value** | `old_value` | Data | Value before the change. |
| **New Value** | `new_value` | Data | Value after the change. |
| **Changed By** | `changed_by` | Link → User | The Frappe user who saved the change. |
| **Changed On** | `changed_on` | Datetime | Timestamp of the save (`v.creation`). |

## How numbers are calculated

The report queries `tabVersion` for records whose `ref_doctype` is in the `SETTINGS_MAP` (the registry mapping country → settings DocType). Each `Version` record stores a JSON `data` field; the report parses the `changed` array inside it to extract field-level old/new value pairs.

```python
from payroll_africa.engine.registry import SETTINGS_MAP
# SETTINGS_MAP: {"Kenya": "Kenya Payroll Settings", "Uganda": "Uganda Payroll Settings", ...}

for version in versions:
    version_data = json.loads(version.data)
    for change in version_data.get("changed", []):
        field, old_val, new_val = change
        # Emit one row per changed field
```

> **Note:** Frappe's `tabVersion` only records changes for doctypes with **Track Changes** enabled. If **Track Changes** is not enabled on a settings DocType, no history will appear. On the sandbox site, no `Version` records exist for these settings DocTypes, so the report currently returns zero rows.

## Screenshot

![Rate Change Audit Trail showing no changes in the last 3 months](../images/rate-change-audit-trail-01-report.png)

The default date range covers the last three months. No payroll settings were changed during this period on the sample site, so the report shows an empty state. Changes to any country Payroll Settings DocType appear here once saved.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV. Configure an **Auto Email Report** for periodic compliance delivery.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |
| System Manager | ✓ Run |

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md) — global enable/disable per country
- Country-specific settings DocTypes (e.g. Kenya Payroll Settings, Uganda Payroll Settings) — where rates are configured
