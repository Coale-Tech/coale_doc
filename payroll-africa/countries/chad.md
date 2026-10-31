---
title: Chad
order: 100
---

Chad is supported by `ChadCalculator` (`calculators/chad.py`) and paid in Central African CFA francs (XAF). The calculator is meant to compute:

- CNPS pension (employee and employer) and CNPS family allowances, on pay capped at eight times the minimum wage.
- Work-injury insurance by risk class, on uncapped gross.
- Progressive PIT on annualised pay after the employee pension contribution.

**On this site the calculator fails on every call.** It reads a settings field named `cnps_family_rate`, which does not exist; the DocType's field is `family_allowances_rate`. See the limitations below. Setup seeds **Chad Payroll Settings** only. The site has no Chad company or employees.

The registry key is `Chad` (`engine/registry.py:44`). The enable flag is `enable_chad` (`boot.py:47`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNPS Pension Employee | Employee | min(gross, `minimum_wage` × 8) | `cnps_pension_employee_rate` or 3.5% | `cnps_pension_employee_rate`, `minimum_wage` |
| CNPS Pension Employer | Employer | min(gross, `minimum_wage` × 8) | `cnps_pension_employer_rate` or 7% | `cnps_pension_employer_rate`, `minimum_wage` |
| CNPS Family Allowances | Employer | min(gross, `minimum_wage` × 8) | `cnps_family_rate` or 7.5%. The field does not exist, so the call crashes. | intended: `family_allowances_rate` |
| Work Injury Insurance | Employer | Gross, uncapped | Class 1 = 2%, 2 = 3%, 3 = 5% (other values use 2%) | `work_injury_risk_class` |
| PIT | Employee | (gross − CNPS Pension Employee) × 12 | Hardcoded annual brackets 10.5% – 30% above 800,000 | None |

With the live minimum wage of 60,000, the contribution ceiling is 480,000 a month.

## Settings

**Chad Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/chad-payroll-settings`.

![Chad Payroll Settings form](../images/chad-01-settings.png)

The form's Currency fields show the site default currency symbol (`Sh`); the values are XAF.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | No code reads this field. The real switch is **Payroll Africa Settings > Enable Chad** (`enable_chad`). |
| **CNPS** section | | | | | |
| CNPS Employee Rate | `cnps_pension_employee_rate` | Percent | 3.5 | 3.5 | — |
| CNPS Employer Rate | `cnps_pension_employer_rate` | Percent | 7.5 | 7 | — |
| CNPS Ceiling (XAF) | `cnps_ceiling` | Currency | 0 | 500,000 | Not read; the ceiling is `minimum_wage` × 8. |
| Monthly Minimum Wage (XAF) | `minimum_wage` | Currency | 60000 | 60,000 | The ceiling is this value × 8. The code falls back to 75,000 when it is empty. |
| Family Allowances Rate | `family_allowances_rate` | Percent | 6 | 7.5 | Not read; the code reads `cnps_family_rate`. |
| Work Injury Risk Class (1-3) | `work_injury_risk_class` | Int | 1 | 1 | — |
| **PIT** section | | | | | |
| Tax-Free Threshold (XAF) | `pit_threshold` | Currency | 0 | 0 | Not read. |
| **Chad Tax Bands** section | | | | | |
| Chad Tax Bands | `pit_bands` | Table (Chad PIT Band) | — | 6 rows | Not read. |

**Chad PIT Band** has three columns, all required: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:2915-2922`) match the live site:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 800,000 | 0 |
| 800,001 | 6,000,000 | 10.5 |
| 6,000,001 | 7,500,000 | 15 |
| 7,500,001 | 9,000,000 | 20 |
| 9,000,001 | 12,000,000 | 25 |
| 12,000,001 | 0 (no limit) | 30 |

The values are annual. The calculator's hardcoded brackets match these rows, but the calculator does not read the table.

## How income tax is computed

`compute()` (`calculators/chad.py:18-56`) runs in this order:

1. Base = min(gross, (`minimum_wage` or 75,000) × 8) (`_get_contribution_base`, lines 58-61).
2. Pension employee and employer = base × rate (lines 25-32).
3. Family allowances = base × (`cnps_family_rate` or 7.5)/100 (line 35). On a real settings document this line raises the error below.
4. Work injury = gross × class rate (lines 41-46).
5. Taxable = max(gross − pension employee, 0).

`_compute_pit(taxable)` (lines 63-96) then works out the tax:

1. Annual = taxable × 12. If the annual amount is 800,000 or less, PIT = 0.
2. The hardcoded brackets (lines 82-88) are: 800,000–6,000,000 at 10.5%; 6,000,000–7,500,000 at 15%; 7,500,000–9,000,000 at 20%; 9,000,000–12,000,000 at 25%; above 12,000,000 at 30%.
3. Monthly PIT = annual tax / 12.

The function's docstring (lines 64-74) lists a different scale: 0–900,000 at 0%, then 5%, 10%, 15%, 20%, 25% and 30% above 48,000,000. The code does not use it.

## Worked examples

On the site, `calculate_deductions(country="Chad", gross_pay=…)` fails for every amount with:

```
AttributeError: 'ChadPayrollSettings' object has no attribute 'cnps_family_rate'
```

The figures below come from running the same `ChadCalculator` code outside the site, with the live values passed as a `frappe._dict`. A `frappe._dict` returns `None` for `cnps_family_rate`, so the 7.5% fallback applies. The settings used are employee 3.5%, employer 7%, minimum wage 60,000 (ceiling 480,000), and risk class 1.

> **Unverified:** These numbers are not output of the site, because the site calculator crashes. They show what the code computes once the field name is fixed. Live `family_allowances_rate` is also 7.5, so the family figures would not change.

| Gross (XAF) | CNPS Pension Employee | CNPS Pension Employer | CNPS Family Allowances | Work Injury Insurance | PIT | Employee total | Net pay | Cost to company |
|---|---|---|---|---|---|---|---|---|
| 150,000 | 5,250 | 10,500 | 11,250 | 3,000 | 8,198.75 | 13,448.75 | 136,551.25 | 174,750 |
| 400,000 | 14,000 | 28,000 | 30,000 | 8,000 | 33,530 | 47,530 | 352,470 | 466,000 |
| 800,000 | 16,800 (base 480,000) | 33,600 | 36,000 | 16,000 | 97,550 | 114,350 | 685,650 | 885,600 |

Worked PIT at 400,000:

1. Taxable is 386,000, which is 4,632,000 a year.
2. Tax = (4,632,000 − 800,000) × 10.5% = 402,360.
3. Monthly PIT = 402,360 / 12 = **33,530**.

## Salary structure and components created by setup

`setup_chad()` (`setup.py:2897-2899`) only calls `_create_chad_settings()` (`setup.py:2902-2926`). That function seeds the values above when `pit_bands` is empty. It creates no components, Income Tax Slab or salary structure.

On this site, other countries' setup already created these components: **CNPS Family Allowances** (Employer Contribution, FA), **Work Injury Insurance** (Employer Contribution, WII) and **PIT** (Deduction).

**CNPS Pension Employee** and **CNPS Pension Employer** do **not** exist. Create them as Deduction (exempt from income tax) and Employer Contribution before using Chad. See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Chad CNPS Remittance](../reports/chad-cnps-remittance.md)
- [Chad PIT Return](../reports/chad-pit-return.md)

## Edge cases and known limitations

1. **Calculator crash (blocking).** `chad.py:35` reads `self.settings.cnps_family_rate`, but the DocType field is `family_allowances_rate`.
   - Expected: five rows.
   - Actual: `AttributeError` from `calculate_deductions`.
   - [INFERENCE] Because `apply_regional_deductions` has no error handling (`engine/salary_slip.py:32`) and runs inside HRMS `calculate_net_pay` (`hrms/payroll/doctype/salary_slip/salary_slip.py:866`), a Chad slip cannot be calculated while **Enable Chad** is on.
   - The unit test passes `cnps_family_rate=7.5` in a mock settings object (`tests/test_tier3_calculators.py:297-300`), which hides the bug.
2. **`cnps_ceiling`, `pit_threshold` and `pit_bands` are ignored.** The ceiling is `minimum_wage` × 8, and the PIT brackets are hardcoded.
3. **Default mismatches.** The JSON defaults are employer 7.5% and family 6%. Setup seeds 7% and 7.5%. The code falls back to 7%, 7.5% and a minimum wage of 75,000, while the JSON minimum wage is 60,000.
4. **Missing pension components.** Without **CNPS Pension Employee** and **CNPS Pension Employer**, the engine logs "Payroll Africa: Missing Salary Component" and drops the rows (`engine/salary_slip.py:101-106`).
5. **The PIT docstring disagrees with the code** (`chad.py:64-74` versus 82-88).

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
