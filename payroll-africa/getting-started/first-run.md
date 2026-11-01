---
title: First Run and Country Setup
order: 20
---

After installation, the first task is to verify that the right countries are enabled and that each employee is mapped to a country. This page covers the auto-enable mechanism, manual country toggling, and the checks to run before processing the first payroll.

## Auto-enable from companies

During `after_install`, the app calls `auto_enable_from_companies()`, which reads every Company's `country` field and enables the matching checkbox in [Payroll Africa Settings](payroll-africa-settings.md). This is **additive only** — it never disables a country.

If your site already has companies in Kenya, Zambia, and South Africa when the app is installed, those three countries will be enabled in one step. You do not need to tick them manually.

### Adding a new company later

When you save a new Company record, the `Company.after_insert` hook fires `enable_country_on_company_insert`, which enables that company's country (if it maps to a supported country) in the same additive way. No restart is needed.

### Triggering auto-enable manually via the API

If you need to re-sync after adding companies in bulk (e.g. after a data import), call:

```python
# bench --site <site> console
import frappe, payroll_africa.setup as s
frappe.set_user("Administrator")
result = s.auto_enable_from_companies()
frappe.db.commit()
print(result)  # {"newly_enabled": <n>}
```

## Verifying the install

1. Navigate to **Payroll Africa Settings** (`/desk/payroll-africa-settings`). The **Enable Payroll Africa** checkbox should be on, and the countries matching your companies should be ticked.

2. Open any **Employee** record. You should see a **Payroll Country** field in the **Company Details** section (inserted after the `company` field). Its value should match the employee's company country or the intended override country. See [Country Resolution](country-resolution.md).

3. Open the **Salary Structure** list (`/desk/salary-structure`). You should see draft `<Country> Payroll Template` structures (45 on the sample site, e.g. `Kenya Payroll Template`, `Zambia Payroll Template`), created by the install/migrate setup.

4. Open the **Income Tax Slab** list (`/desk/income-tax-slab`). Slabs such as `Uganda PAYE 2025` and `Zambia PAYE 2025` should be present (45 on the sample site). See [Salary Components and Structures](../reference/salary-components-and-structures.md#income-tax-slabs).

5. Create a **test Salary Slip** in draft mode for a Kenya employee. Go to the **Earnings & Deductions** tab. Deduction rows for `NSSF Employee`, `SHIF`, `Housing Levy`, and `PAYE` should be auto-populated by the Kenya calculator; `NSSF Employer`, `Employer Housing Levy`, and `NITA` should appear as statistical rows (they do not reduce net pay).

## Enabling additional countries

`auto_enable_from_companies` only enables countries that some Company already uses. You can switch any other country on at any time, for example before you create its first company:

1. Go to **Payroll Africa Settings**.
2. Find the country's checkbox in its section.
3. Tick the country checkbox.
4. Save.

The change takes effect immediately for new Salary Slips. The workspace sidebar and Salary Component dropdowns update on the next page load — no bench restart required.

## Disabling a country

Untick its checkbox in **Payroll Africa Settings** and save. The engine skips employees in that country on future slip saves — no deduction rows are computed and no error is raised. Existing submitted slips are not affected. The country's salary components are hidden from the Salary Structure component dropdowns.

> **Error on calculator failure:** if the country remains enabled but the calculator crashes (e.g. after a corrupted settings record), the engine logs the traceback to **Error Log** (title `Payroll Africa: calculator failed for <country>`) and raises a `frappe.ValidationError` — the slip save fails visibly rather than silently producing a slip with no deductions.

## Country settings default rates

Each country's Settings DocType is pre-populated with statutory rates at install time. The sample company site for this documentation (Kenya) shows the following rates in effect:

| Setting | Value |
|---------|-------|
| Effective From | 2025-01-01 |
| Personal Relief | KES 2,400 / month |
| SHIF Rate | 2.75% (minimum KES 300) |
| AHL Employee Rate | 1.5% |
| AHL Employer Rate | 1.5% |
| NSSF Tier I Rate | 6%, cap KES 540 (Tier I ceiling KES 9,000) |
| NSSF Tier II Rate | 6%, cap KES 5,940 |
| NITA | KES 50 flat |

Each country Settings DocType also has an **Enabled (informational)** checkbox (field `enabled`). This checkbox is **not** read by the engine; it is a human-readable indicator only. The actual runtime gate is the country's `enable_<country>` checkbox in **Payroll Africa Settings**.

Rates are updated in each country's Settings DocType when statutory changes are gazetted. See [Changing Statutory Rates](../workflows/changing-statutory-rates.md).
