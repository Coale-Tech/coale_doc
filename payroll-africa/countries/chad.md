---
title: Chad
order: 100
---

Chad is supported by `ChadCalculator` (`calculators/chad.py`) and paid in Central African CFA francs (XAF). The calculator is meant to compute:

- CNPS pension (employee and employer) and CNPS family allowances, on pay capped at eight times the minimum wage.
- Work-injury insurance by risk class, on uncapped gross.
- Progressive PIT on annualised pay after the employee pension contribution.

Chad is supported by `ChadCalculator` (`calculators/chad.py`) and paid in Central African CFA francs (XAF). Setup seeds **Chad Payroll Settings** and creates five salary components. The site has no Chad company or employees, so the examples come from the calculator API.

The registry key is `Chad` (`engine/registry.py:44`). The enable flag is `enable_chad` (`boot.py:47`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNPS Pension Employee | Employee | min(gross, ceiling) | `cnps_pension_employee_rate` or 3.5% | `cnps_pension_employee_rate`, `cnps_ceiling`, `minimum_wage` |
| CNPS Pension Employer | Employer | min(gross, ceiling) | `cnps_pension_employer_rate` or 7% | `cnps_pension_employer_rate`, `cnps_ceiling`, `minimum_wage` |
| CNPS Family Allowances | Employer | min(gross, ceiling) | `family_allowances_rate` or 7.5% | `family_allowances_rate` |
| Work Injury Insurance | Employer | Gross, uncapped | Class 1 = 2%, 2 = 3%, 3 = 5% (other values use 2%) | `work_injury_risk_class` |
| PIT | Employee | (gross − CNPS Pension Employee) × 12 | `pit_bands` rows if populated; hardcoded annual brackets 10.5% – 30% above 800,000 | `pit_bands` |

The ceiling is `cnps_ceiling` when that field is non-zero; otherwise `minimum_wage` × 8. With the live `cnps_ceiling` of 500,000, the CNPS pension contribution caps at 500,000 a month.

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
| CNPS Ceiling (XAF) | `cnps_ceiling` | Currency | 0 | 500,000 | Read when non-zero; then used as the CNPS contribution ceiling. Falls back to `minimum_wage` × 8 when zero or empty. |
| Monthly Minimum Wage (XAF) | `minimum_wage` | Currency | 60000 | 60,000 | Fallback ceiling when `cnps_ceiling` is zero. The code falls back to 75,000 when `minimum_wage` is also empty. |
| Family Allowances Rate | `family_allowances_rate` | Percent | 6 | 7.5 | — |
| Work Injury Risk Class (1-3) | `work_injury_risk_class` | Int | 1 | 1 | — |
| **PIT** section | | | | | |
| Tax-Free Threshold (XAF) | `pit_threshold` | Currency | 0 | 0 | Not read. |
| **Chad Tax Bands** section | | | | | |
| Chad Tax Bands | `pit_bands` | Table (Chad PIT Band) | — | 6 rows | Read when populated. |

**Chad PIT Band** has three columns, all required: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:2915-2922`) match the live site:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 800,000 | 0 |
| 800,001 | 6,000,000 | 10.5 |
| 6,000,001 | 7,500,000 | 15 |
| 7,500,001 | 9,000,000 | 20 |
| 9,000,001 | 12,000,000 | 25 |
| 12,000,001 | 0 (no limit) | 30 |

The values are annual. The calculator's hardcoded brackets match these rows. When `pit_bands` is populated, the table is used; otherwise the hardcoded brackets apply.

## How income tax is computed

`compute()` (`calculators/chad.py:18-56`) runs in this order:

1. Ceiling = `cnps_ceiling` when non-zero; otherwise (`minimum_wage` or 75,000) × 8 (`_get_contribution_base`, lines 58-65). Live ceiling: 500,000.
2. Base = min(gross, ceiling).
3. Pension employee and employer = base × rate (lines 25-32).
4. Family allowances = base × `family_allowances_rate` / 100 (line 35). Live: 7.5%.
5. Work injury = gross × class rate (lines 41-46).
6. Taxable = max(gross − pension employee, 0).

`_compute_pit(taxable)` (lines 63-96) then works out the tax:

1. Annual = taxable × 12. If annual ≤ 800,000, PIT = 0.
2. The `pit_bands` table is read when it contains rows (live: six seeded rows). The bands are applied cumulatively to the annual income. When the table is empty, the hardcoded brackets apply: 800,000–6,000,000 at 10.5%; 6,000,000–7,500,000 at 15%; 7,500,000–9,000,000 at 20%; 9,000,000–12,000,000 at 25%; above 12,000,000 at 30%.
3. Monthly PIT = annual tax / 12.

## Worked examples

These figures come from `payroll_africa.api.calculate_deductions(country="Chad", gross_pay=…)` on the site. Live settings: pension employee 3.5%, pension employer 7%, ceiling 500,000 (`cnps_ceiling`), family allowances 7.5%, risk class 1 (work injury 2%).

| Gross (XAF) | CNPS Pension Employee | CNPS Pension Employer | CNPS Family Allowances | Work Injury Insurance | PIT | Employee total | Net pay | Cost to company |
|---|---|---|---|---|---|---|---|---|
| 200,000 | 7,000 | 14,000 | 15,000 | 4,000 | 13,264.99 | 20,264.99 | 179,735.01 | 233,000 |
| 500,000 | 17,500 (capped) | 35,000 | 37,500 | 10,000 | 43,662.49 | 61,162.49 | 438,837.51 | 582,500 |
| 1,000,000 | 17,500 (capped) | 35,000 | 37,500 | 20,000 | 147,374.94 | 164,874.94 | 835,125.06 | 1,092,500 |

Worked PIT at 500,000:

1. CNPS Pension Employee is 17,500 (3.5% × 500,000, already at the 500,000 ceiling). Taxable = 482,500, annual = 5,790,000.
2. From the `pit_bands` table: (5,790,000 − 800,001) × 10.5% = 4,989,999 × 10.5% = **523,949.90**. Monthly = **43,662.49**.

## Salary structure and components created by setup

`setup_chad()` (`setup.py:2897-2899`) calls `_create_chad_settings()` (which seeds all values above when `pit_bands` is empty) and `_create_chad_salary_components()` (which upserts CNPS Pension Employee, CNPS Pension Employer, CNPS Family Allowances, Work Injury Insurance and PIT). It creates no Income Tax Slab or salary structure.

Build a Chad salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Chad CNPS Remittance](../reports/chad-cnps-remittance.md)
- [Chad PIT Return](../reports/chad-pit-return.md)

## Edge cases and known limitations

1. **`pit_threshold` and `pit_bands` fallback/seeded mismatch.** The seeded pit_bands and hardcoded brackets both give the same results; however, `pit_threshold` is not read.
2. **Default mismatches.** The JSON defaults are employer 7.5% and family 6%. Setup seeds 7% and 7.5%. The code falls back to 7% and 7.5% (and minimum wage 75,000), while the JSON minimum wage is 60,000.
3. **The PIT docstring disagrees with the code** (`chad.py:64-74` versus 82-88).

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
