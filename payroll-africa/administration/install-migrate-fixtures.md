---
title: Install, Migrate, and Fixtures
order: 40
---

Payroll Africa creates significant configuration on install and keeps it up-to-date on every migrate. This page explains what each lifecycle hook does and what records it touches.

## Custom fields

The app adds four custom fields to three stock DocTypes (applied during both install and migrate via `frappe.custom.doctype.custom_field.custom_field.create_custom_fields`):

### Employee

| Fieldname | Label | Type | Insert After | Purpose |
|---|---|---|---|---|
| `payroll_country` | Payroll Country | Link → Country | `company` | Override the company's country for statutory deduction routing. Falls back to `Company.country` if blank. |
| `zm_statutory_section` | Zambia Statutory IDs | Section Break (collapsible) | `payroll_country` | Groups Zambia-specific ID fields |
| `zm_tpin` | ZRA TPIN | Data | `zm_statutory_section` | Zambia Revenue Authority Taxpayer Identification Number |
| `zm_nrc` | NRC Number | Data | `zm_tpin` | Zambia National Registration Card number |
| `zm_statutory_column` | — | Column Break | `zm_nrc` | Layout column break |
| `zm_napsa_no` | NAPSA Number | Data | `zm_statutory_column` | Zambia NAPSA membership number |
| `zm_nhima_no` | NHIMA Number | Data | `zm_napsa_no` | Zambia NHIMA membership number |

### Salary Structure Assignment

| Fieldname | Label | Type | Insert After | Purpose |
|---|---|---|---|---|
| `payroll_country` | Payroll Country | Link → Country | `employee` | Date-effective country override for this assignment. Takes priority over `Employee.payroll_country` and `Company.country`. |
| `payroll_africa_section` | Payroll Africa | Section Break | `payroll_cost_centers` | Groups Payroll Africa notes |
| `payroll_africa_notes` | Payroll Africa Notes | Small Text | `payroll_africa_section` | Free-text notes field for this assignment |

### Salary Component

| Fieldname | Label | Type | Insert After | Purpose |
|---|---|---|---|---|
| `payroll_africa_section` | Kenya Statutory Tags | Section Break (collapsible) | `description` | Groups the P9A/P10A tag fields |
| `p9a_tax_deduction_card_type` | P9A Tax Deduction Card Type | Select | `payroll_africa_section` | Maps this component to a column in the Kenya P9A annual return. Options: Basic Salary, Benefits NonCash, Housing Levy, SHIF, PAYE Tax, Personal Relief, Insurance Relief, and more. |
| `p10a_tax_deduction_card_type` | P10A Tax Deduction Card Type | Select | `p9a_tax_deduction_card_type` | Maps this component to a column in the Kenya P10A annual return. Options: Basic Salary, Housing Allowance, Transport Allowance, Housing Levy, SHIF, PAYE Tax, and more. |

The app also extends the **Salary Component `type`** field's options via a Property Setter to add `"Employer Contribution"` alongside the stock `"Earning"` and `"Deduction"` values.

## Fixtures

`hooks.py` declares one fixture:

```python
fixtures = [
    {
        "doctype": "Income Tax Slab",
        "filters": [["name", "in", [
            "Kenya PAYE 2025", "Uganda PAYE 2025", "Tanzania PAYE 2025",
            "Rwanda PAYE 2025", "Burundi PAYE 2025", "Malawi PAYE 2025",
            "Zambia PAYE 2025", "DRC PAYE 2025", "Nigeria PAYE 2025",
            "Mozambique PAYE 2025", "Angola PAYE 2025", "Ghana PAYE 2025",
            "Ethiopia PIT 2025", "South Africa PAYE 2025", "Egypt IT 2025",
            "Botswana PAYE 2025", "Morocco IR 2025", "Ivory Coast ITS 2025",
            "Tunisia IRPP 2025", "Namibia PAYE 2025", "Madagascar IRSA 2025",
        ]]],
    },
]
```

These 21 Income Tax Slabs are exported to `fixtures/income_tax_slab.json` and installed via `bench migrate`. They are also created programmatically by `setup_<country>()` if missing, so they exist regardless of whether `bench migrate --reset-global-fixtures` has been run.

Three additional custom fields are also exported in `fixtures/custom_field.json` (the `Employee-payroll_country`, `Salary Component-payroll_africa_section`, `Salary Component-p9a_tax_deduction_card_type`, and `Salary Component-p10a_tax_deduction_card_type` records). These duplicate what `_setup_custom_fields()` creates programmatically; the fixture ensures they survive a `bench export-fixtures`.

## after_install

Called once when the app is first installed (`bench get-app ... && bench --site <site> install-app payroll_africa`).

```
after_install → setup.after_install
  ├── _run_setup()
  │   ├── _ensure_currencies()        — creates 42 Currency records if missing
  │   ├── _setup_custom_fields()      — creates/updates all custom fields above
  │   └── setup_<country>() × 54     — creates Settings DocTypes, Salary Components,
  │                                     Income Tax Slabs, Salary Structures for each country
  │       └── setup_desktop_icon()   — creates the Desktop Icon under Frappe HR
  └── auto_enable_from_companies()   — reads all existing Company.country values
                                       and enables matching COUNTRY_FIELD_MAP fields
                                       in Payroll Africa Settings (additive only)
```

`auto_enable_from_companies()` enables the master `enabled` switch if at least one company maps to a supported country.

## after_migrate

Called after every `bench migrate`. Its body is identical to `after_install` minus the `auto_enable_from_companies()` call:

```
after_migrate → setup.after_migrate
  └── _run_setup()   — same as above (idempotent: skips records that already exist)
```

Running `after_migrate` is safe to repeat: `_ensure_currencies()` skips existing currencies, `_setup_custom_fields()` uses `create_custom_fields` which is idempotent, and each `setup_<country>()` checks `frappe.db.exists(...)` before inserting any record.

## Company after_insert hook

```python
doc_events = {
    "Company": {
        "after_insert": "payroll_africa.setup.enable_country_on_company_insert",
    },
}
```

When a new Company is created, `enable_country_on_company_insert` reads `doc.country`, maps it through `COUNTRY_FIELD_MAP` (with aliases `"Cape Verde"→"Cabo Verde"` and `"Swaziland"→"Eswatini"`), and enables the corresponding flag in Payroll Africa Settings — additive only, never disabling existing flags. It also clears the `payroll_africa_enabled_countries` boot cache.

## Patches

`patches.txt` declares two post-model-sync patches:

| Patch module | What it fixes |
|---|---|
| `payroll_africa.patches.fix_custom_field_names` | Renames legacy custom field names that changed in an earlier migration |
| `payroll_africa.patches.fix_zambia_paye_annual_slab` | Rewrites Zambia PAYE 2025 slab bands to annual amounts (HRMS annualises monthly), and sets `NAPSA Employee ZM.exempted_from_income_tax = 0` |

## before_uninstall

Called when the app is uninstalled (`bench --site <site> uninstall-app payroll_africa`).

```
before_uninstall → setup.before_uninstall
  ├── _remove_desktop_icon()        — deletes the Desktop Icon record
  ├── _remove_salary_structures()   — deletes template Salary Structures (21 countries)
  ├── _remove_salary_components()   — deletes all statutory Salary Components
  ├── _remove_income_tax_slabs()    — deletes the 21 Income Tax Slabs listed above
  └── _remove_custom_fields()       — deletes the 4 Custom Field records:
                                       Employee-payroll_country,
                                       Salary Component-payroll_africa_section,
                                       Salary Component-p9a_tax_deduction_card_type,
                                       Salary Component-p10a_tax_deduction_card_type
```

> **Warning:** `before_uninstall` does **not** delete country Settings DocTypes (e.g. `Kenya Payroll Settings`, `Uganda Payroll Settings`) or their band child-table records. Uninstalling the app removes the DocType definitions from the database, which causes any residual data to become orphaned. Run `bench migrate` after uninstall to clean up.

> **Warning:** The Zambia-specific Employee custom fields (`zm_tpin`, `zm_nrc`, `zm_napsa_no`, `zm_nhima_no`, `zm_statutory_section`, `zm_statutory_column`) and the Salary Structure Assignment custom fields (`payroll_africa_section`, `payroll_africa_notes`) are not listed in `_remove_custom_fields()` and will remain as orphan Custom Field records after uninstall. Delete them manually from **Customise Form** if needed.
