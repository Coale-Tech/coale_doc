---
title: Troubleshooting
order: 60
---

This page maps observable symptoms to root causes in the Payroll Africa code and provides verified fixes.

## Symptom / cause / fix table

| Symptom | Root cause | Fix |
|---|---|---|
| **Deductions do not appear on a Salary Slip** | Country not enabled, or master switch off | Enable the country in [Payroll Africa Settings](../getting-started/payroll-africa-settings.md); ensure the **Enabled** master checkbox is on |
| **Deductions do not appear on a Salary Slip** | Employee has no `payroll_country`, and `Company.country` is not in `COUNTRY_FIELD_MAP` | Set `Employee.payroll_country` to a supported country, or correct `Company.country` |
| **Deductions do not appear on a Salary Slip** | `Payroll Africa Settings` DocType does not exist (app not migrated) | Run `bench --site <site> migrate` |
| **Deductions do not appear on a Salary Slip** | `get_calculator()` returns `None` — country's Settings DocType is missing | Run `bench --site <site> migrate` to trigger `after_migrate` and recreate Settings |
| **Error Log: "Payroll Africa: Missing Salary Component"** | A required Salary Component (e.g. `NSSF Employee`) was deleted | Run `bench --site <site> migrate`; `_run_setup()` will recreate the component |
| **Country not enabled after install** | `auto_enable_from_companies()` ran before any Company was created | Open **Payroll Africa Settings** and manually enable the required countries; or run `payroll_africa.setup.auto_enable_from_companies()` from the console |
| **Sidebar shows countries that are disabled** | Boot cache is stale (TTL 1 hour) | Clear cache: `frappe.cache.delete_value("payroll_africa_enabled_countries")`; reload the browser |
| **Salary Component dropdown shows all countries** | `payroll_africa_sidebar.js` not loaded — JS assets not built | Run `bench build --app payroll_africa` |
| **Duplicate Income Tax Slab name error on migrate** | Two apps or migrations tried to create the same slab | Delete the duplicate from **Payroll → Setup → Income Tax Slab**; run migrate again |
| **"Payroll settings not found for \<country\>"** | `SETTINGS_MAP` entry exists but the Settings DocType was deleted | Run `bench --site <site> migrate` to recreate the Settings DocType |
| **PAYE computed twice (double tax)** | Both the HRMS India/regional override and Payroll Africa are active | Payroll Africa uses `override_doctype_class` for `Salary Slip`, not `regional_overrides`. Ensure no conflicting HRMS regional override is set for your country |
| **Rounding differences (1–2 units in local currency)** | HRMS annualises income tax slabs (multiplies monthly gross by 12 then divides); rounding accumulates | Expected behaviour. The slab bands in the Zambia patch are already annual amounts to match this. Accept the difference or use a band adjustment line in the Income Tax Slab |
| **Permission error on Salary Slip save** | HR User lacks write permission on a Salary Component or Income Tax Slab | Grant the role `HR User` at least Read permission on `Salary Component` and `Income Tax Slab` |
| **`calculate_deductions` API returns empty deductions** | `Payroll Africa Settings` exists but has no countries enabled | Enable at least one country; or check that `frappe.has_permission("Salary Slip", "read")` passes for the calling user |

## Country resolution order

The engine resolves an employee's payroll country in this priority order (code in `engine/hooks.py:get_employee_country`):

1. `Salary Structure Assignment.payroll_country` — the most recent submitted SSA whose `from_date ≤ slip.start_date`
2. `Employee.payroll_country`
3. `Company.country`

If none of these yields a value, or the resolved country is not in `COUNTRY_FIELD_MAP`, no deductions are applied.

## Error logs

Payroll Africa logs errors to the Frappe **Error Log** (accessible at **System → Logs → Error Log**). The only error it logs itself is:

```
Title: Payroll Africa: Missing Salary Component
Message: Salary Component '<name>' not found. Run Setup Wizard or bench migrate.
```

This fires in `engine/salary_slip.py:_set_component_amount` when the component does not exist in the database. It means the country's setup has not been run (or the component was manually deleted).

To search for Payroll Africa errors:

1. Go to **System → Logs → Error Log**.
2. Add a filter: **Title** Contains `Payroll Africa`.
3. Review the **Error** column for the full traceback.

> No Payroll Africa error log entries are present on the sample site, indicating all salary slips were processed successfully.

## Employee country resolution: diagnostic script

```python
# bench --site <site> console
import frappe
from payroll_africa.engine.hooks import get_employee_country

employee = "HR-EMP-00001"  # replace with actual employee ID
company = frappe.db.get_value("Employee", employee, "company")
slip_structure = frappe.db.get_value(
    "Salary Structure Assignment",
    {"employee": employee, "docstatus": 1},
    "salary_structure"
)

country = get_employee_country(
    employee, company,
    salary_structure=slip_structure,
    on_date="2026-03-01"
)
print("Resolved country:", country)
```

## Is a country enabled? Diagnostic

```python
# bench --site <site> console
import frappe
from payroll_africa.engine.salary_slip import _is_country_enabled
print(_is_country_enabled("Kenya"))   # True / False
print(_is_country_enabled("Uganda"))
```

## Recalculating existing draft slips after a rate change

After updating statutory rates in a country's Settings DocType, recalculate all draft slips for the affected date range:

```python
# bench --site <site> console
import frappe, json
frappe.set_user("Administrator")
from payroll_africa.api import recalculate_salary_slips
result = recalculate_salary_slips(
    country="Kenya",
    from_date="2026-03-01",
    to_date="2026-03-31",
)
print(json.dumps(result, indent=2))
# {"updated": 60, "errors": [], "message": "60 salary slip(s) recalculated for Kenya"}
```

Only **draft** (`docstatus=0`) slips are recalculated. Submitted slips cannot be modified; amend them if a correction is needed after submission.

## Currency rounding

All amounts are rounded with `frappe.utils.flt(amount, 2)` before being written to the slip row. The `precision` argument on the row is respected when updating existing rows. For currencies with no minor units (e.g. UGX, TZS, RWF, XOF) rounding to 2 decimal places is harmless but may produce `.00` suffixes in reports.
