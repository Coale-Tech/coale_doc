---
title: Cabo Verde
order: 70
---

Cabo Verde uses the Cape Verdean escudo (CVE). `CaboVerdeCalculator` (`calculators/cabo_verde.py`) computes:

- INPS social security for employee and employer, capped at `inps_ceiling` (CVE 80,000 on this site)
- employer work injury insurance by risk class, also applied to the capped contribution base
- the IRPC income tax, stored on the `PIT` component, reading from `pit_bands` when the table is populated and falling back to three hardcoded brackets above a CVE 220,000 annual threshold

No employees on this site have `payroll_country` = Cabo Verde. The worked examples below come from `payroll_africa.api.calculate_deductions`.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| INPS Employee | Employee | `min(gross, inps_ceiling)` | 8.5% | `inps_employee_rate` (fallback 8.5) |
| INPS Employer | Employer | same base | 16% | `inps_employer_rate` (fallback 16) |
| Work Injury Insurance | Employer | `min(gross, inps_ceiling)` (same base as INPS) | risk class 1 = 2%, 2 = 4%, 3 = 6% (live class 2 → 4%) | `work_injury_rate` (fallback class 1 = 2%) |
| PIT (IRPC) | Employee | `gross − INPS Employee`, × 12 | 0% up to CVE 220,000/yr, then 16.5/23.1/27.5% | `pit_bands` (read first; falls back to hardcoded when empty) |

The ceiling is `inps_ceiling or 80000` (`cabo_verde.py:19`).

## Settings

**Cabo Verde Payroll Settings** is a Single DocType at `/app/cabo-verde-payroll-settings`. The engine applies Cabo Verde deductions only when **Enable Payroll Africa** (`enabled`) and **Cabo Verde** (`enable_cabo_verde`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Cabo Verde Payroll Settings form with INPS, IRPC and tax band sections](../images/cabo-verde-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| INPS | INPS Employee Rate | `inps_employee_rate` | Percent | 8.5 | 8.5 | Yes |
| INPS | INPS Employer Rate | `inps_employer_rate` | Percent | 16 | 16 | Yes |
| INPS | INPS Ceiling (CVE) | `inps_ceiling` | Currency | 80,000 | 80,000 | Yes |
| INPS | Work Injury Rate | `work_injury_rate` | Percent | 1 | 2 | Yes |
| IRPC | Tax-Free Threshold (CVE) | `tax_free_threshold` | Currency | 220,000 | 220,000 | Yes |
| Cabo Verde Tax Bands | Cabo Verde Tax Bands | `pit_bands` | Table (Cabo Verde IRPC Band) | — | 4 rows | Yes |

No field has a description. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of CVE.

**Cabo Verde IRPC Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 220,000 | 0 |
| 220,001 | 960,000 | 16.5 |
| 960,001 | 1,800,000 | 23.1 |
| 1,800,001 | 0 | 27.5 |

The table matches the hardcoded brackets and is the primary source: the calculator reads it first and only falls back to the hardcoded brackets when the table is empty. Editing `tax_free_threshold` adjusts the annual income threshold used when the table is empty.

## How income tax is computed

1. Taxable pay is `max(gross − INPS Employee, 0)` (`cabo_verde.py:33`).
2. Annual taxable pay is the monthly figure × 12. At CVE 220,000 or less, tax is 0 (`cabo_verde.py:42`).
3. Tax is charged on each slice: 16.5% from 220,000 to 960,000, 23.1% to 1,800,000, and 27.5% above that.
4. The monthly IRPC is the annual tax ÷ 12. The `PIT` row is returned only when it is above 0.

## Worked examples

These come from `calculate_deductions("Cabo Verde", gross)` with the live settings (`inps_ceiling` = 80,000, `work_injury_rate` = 2 → risk class 2 → 4%).

Work injury is applied to the capped base `min(gross, 80,000)`, the same base as INPS.

| Gross (CVE) | INPS Emp. | INPS Empr. | Work Injury | PIT | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|---:|
| 30,000 | 2,550 | 4,800 | 1,200 | 1,504.24 | 25,945.76 | 36,000 |
| 80,000 | 6,800 | 12,800 | 3,200 | 9,052.99 | 64,147.01 | 96,000 |
| 200,000 | 6,800 | 12,800 | 3,200 | 38,224.94 | 154,975.06 | 216,000 |

- **30,000:** base = 30,000 (below ceiling). WII = 4% × 30,000 = 1,200. INPS_e = 8.5% × 30,000 = 2,550. Taxable = 27,450, annual = 329,400. Tax = (329,400 − 220,000) × 16.5% = 18,051, and 18,051 ÷ 12 = 1,504.25.
- **80,000:** base = 80,000 (at ceiling). WII = 4% × 80,000 = 3,200. INPS_e = 8.5% × 80,000 = 6,800. Taxable = 73,200, annual = 878,400. Tax = 740,000 × 16.5% = 122,100, and 122,100 ÷ 12 = 9,053.
- **200,000:** base = 80,000 (capped). WII = 4% × 80,000 = 3,200. INPS_e = 6,800. Taxable = 193,200, annual = 2,318,400. Tax = 122,100 + 840,000 × 23.1% + 518,400 × 27.5% = 122,100 + 194,040 + 142,560 = 458,700, and 458,700 ÷ 12 = 38,225.

## Salary structure and components created by setup

`setup_cabo_verde()` (`setup.py:3641`) runs four steps:

1. `_create_cabo_verde_settings()` seeds the values above, including `work_injury_rate = 2` (`setup.py:3659`). It skips if bands already exist.
2. `_create_cabo_verde_salary_components()` creates the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PIT | PIT | Deduction | No (variable based on taxable salary) | No |
   | INPS Employee | INPSe | Deduction | Yes | No |
   | INPS Employer | INPSr | Employer Contribution | No | No |
   | Work Injury Insurance | WII | Employer Contribution | No | No / No |

   `Work Injury Insurance` is shared with Guinea. Cabo Verde's setup no longer marks it as statistical or excluded from the total.
3. `_create_cabo_verde_income_tax_slab()` creates **Cabo Verde IRPC 2026** (CVE, effective 2025-01-01). It is a **draft** and is not used by the calculator.
4. `_create_salary_structure()` creates the **Cabo Verde Payroll Template** (CVE, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PIT, INPS Employee. Employer contributions: INPS Employer, Work Injury Insurance.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. Employer components are appended to `deductions` as statistical rows that are not included in the total (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Cabo Verde INPS Remittance](../reports/cabo-verde-inps-remittance.md)
- [Cabo Verde IRPC Return](../reports/cabo-verde-irpc-return.md)

## Edge cases and known limitations

1. **Work Injury Rate stores a risk class, not a rate.** The field is labelled "Work Injury Rate" with type Percent, but the code maps it as a risk class: 1 → 2%, 2 → 4%, 3 → 6%. The live value 2 means class 2 (4%), not 2%. This is correct behaviour but can mislead administrators editing the field.
2. **INPS ceiling cannot be set to zero.** The code uses `inps_ceiling or 80000`, so setting the ceiling to 0 silently applies 80,000. Use a very large value if you need uncapped INPS.
3. **GL accounts on salary components** are filled in automatically for Earning and Deduction components; see [GL accounts on components](../reference/salary-components-and-structures.md#gl-accounts-on-components).

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
