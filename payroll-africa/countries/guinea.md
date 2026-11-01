---
title: Guinea
order: 230
---

Guinea (Conakry) uses the Guinean franc (GNF). `GuineaCalculator` (`calculators/guinea.py`) computes seven components:

- INSS pension (employee and employer)
- INSS family allowances (employer)
- work injury insurance (employer, by risk class)
- AMO health insurance (employee and employer)
- personal income tax (`PIT`)

All INSS and AMO components share a contribution base capped at 8 × `minimum_wage` (GNF 4,400,000 on this site), including work injury insurance. PIT is worked out on annualised taxable pay using hardcoded brackets from 0% to 40%. No employees on this site have `payroll_country` = Guinea, so the examples come from `payroll_africa.api.calculate_deductions`.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| INSS Pension Employee | Employee | `min(gross, minimum_wage × 8)` | 2.5% | `inss_pension_employee_rate` (fallback 2.5) |
| INSS Pension Employer | Employer | same base | 5% | `inss_pension_employer_rate` (fallback 5) |
| INSS Family Allowances | Employer | same base | 3% | `inss_family_rate` (fallback 3) |
| Work Injury Insurance | Employer | `min(gross, minimum_wage × 8)` (same base as pension) | class 1 = 1.5%, 2 = 2.5%, 3 = 4% (live class 1) | `work_injury_risk_class` (fallback 1) |
| AMO Health Employee | Employee | capped base | 1.5% | `amo_employee_rate` (fallback 1.5) |
| AMO Health Employer | Employer | capped base | 1.5% | `amo_employer_rate` (fallback 1.5) |
| PIT | Employee | `gross − INSS Pension Employee − AMO Health Employee`, × 12 | 0% up to GNF 1,200,000/yr, then 5–40% | `pit_bands` (read first; falls back to hardcoded when empty) |

The ceiling is `(minimum_wage or 80000) × 8` (`guinea.py:70-73`). Any risk class other than 1, 2 or 3 falls back to 1.5%.

## Settings

**Guinea Payroll Settings** is a Single DocType at `/app/guinea-payroll-settings`. The engine applies Guinea deductions only when **Enable Payroll Africa** (`enabled`) and **Guinea** (`enable_guinea`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Guinea Payroll Settings form with INSS, AMO, PIT and tax band sections](../images/guinea-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| INSS | INSS Pension Employee Rate | `inss_pension_employee_rate` | Percent | 2.5 | 2.5 | Yes |
| INSS | INSS Pension Employer Rate | `inss_pension_employer_rate` | Percent | 5 | 5 | Yes |
| INSS | Monthly Minimum Wage (GNF) | `minimum_wage` | Currency | 440,000 | 550,000 | Yes (ceiling = × 8) |
| INSS | INSS Family Allowances Rate (Employer) | `inss_family_rate` | Percent | 3 | 3 | Yes |
| INSS | Work Injury Risk Class | `work_injury_risk_class` | Int | 1 | 1 | Yes |
| AMO Health Insurance | AMO Health Employee Rate | `amo_employee_rate` | Percent | 1.5 | 1.5 | Yes |
| AMO Health Insurance | AMO Health Employer Rate | `amo_employer_rate` | Percent | 1.5 | 1.5 | Yes |
| PIT | Tax-Free Threshold (GNF Annual) | `tax_free_threshold` | Currency | 1,200,000 | 1,200,000 | Yes |
| Guinea Tax Bands | Guinea Tax Bands | `pit_bands` | Table (Guinea PIT Band) | — | 6 rows | Yes |

Field descriptions in the DocType:

- `minimum_wage`: "Monthly minimum wage (GNF) — INSS ceiling = 8x this value"
- `work_injury_risk_class`: "1=Low (1.5%), 2=Medium (2.5%), 3=High (4%)"

The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of GNF.

**Guinea PIT Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 1,200,000 | 0 |
| 1,200,000 | 3,000,000 | 5 |
| 3,000,000 | 6,000,000 | 12 |
| 6,000,000 | 12,000,000 | 20 |
| 12,000,000 | 24,000,000 | 30 |
| 24,000,000 | 0 | 40 |

The table matches the hardcoded brackets and is the primary source: the calculator reads it first and falls back to the hardcoded brackets when the table is empty. Editing `tax_free_threshold` adjusts the annual threshold used in the fallback path.

## How income tax is computed

1. Taxable pay is `max(gross − INSS Pension Employee − AMO Health Employee, 0)` (`guinea.py:61`).
2. Annual taxable pay is the monthly figure × 12. At GNF 1,200,000 or less, PIT is 0 (`guinea.py:89-90`).
3. Tax is charged on each slice: 5% from 1,200,000 to 3,000,000, 12% to 6,000,000, 20% to 12,000,000, 30% to 24,000,000, and 40% above that.
4. The monthly PIT is the annual tax ÷ 12. The `PIT` row is returned only when it is above 0.

## Worked examples

These come from `calculate_deductions("Guinea", gross)` with the live settings (ceiling 4,400,000, risk class 1).

| Gross (GNF) | Pension Emp. | Pension Empr. | Family | Work injury | AMO Emp. | AMO Empr. | PIT | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 500,000 | 12,500 | 25,000 | 15,000 | 7,500 | 7,500 | 7,500 | 35,100 | 444,900 | 555,000 |
| 2,000,000 | 50,000 | 100,000 | 60,000 | 30,000 | 30,000 | 30,000 | 413,500 | 1,506,500 | 2,220,000 |
| 5,000,000 | 110,000 | 220,000 | 132,000 | 66,000 | 66,000 | 66,000 | 1,567,100 | 3,256,900 | 5,484,000 |

- **500,000:** taxable 480,000, which is 5,760,000/yr. 1,800,000 × 5% + 2,760,000 × 12% = 421,200, and 421,200 ÷ 12 = 35,100.
- **2,000,000:** taxable 1,920,000, which is 23,040,000/yr. 90,000 + 360,000 + 1,200,000 + 11,040,000 × 30% = 4,962,000, and 4,962,000 ÷ 12 = 413,500.
- **5,000,000:** the base is capped at 4,400,000. Work injury = 1.5% × 4,400,000 = 66,000. Taxable 4,824,000 is 57,888,000/yr. 90,000 + 360,000 + 1,200,000 + 3,600,000 + 33,888,000 × 40% = 18,805,200, and 18,805,200 ÷ 12 = 1,567,100.

## Salary structure and components created by setup

`setup_guinea()` (`setup.py:4242`) does four things:

1. Runs `_create_guinea_settings()`. It skips if `pit_bands` already has rows, and it does not set `tax_free_threshold`.
2. Upserts the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PIT | PIT | Deduction | No (variable based on taxable salary) | No |
   | INSS Pension Employee | INPSe_1 | Deduction | Yes | No |
   | INSS Pension Employer | INPSr_1 | Employer Contribution | No | No |
   | INSS Family Allowances | INSSFa | Employer Contribution | No | No |
   | Work Injury Insurance | WII | Employer Contribution | No | Yes / Yes |
   | AMO Health Employee | AMOe | Deduction | Yes | No |
   | AMO Health Employer | AMOr | Employer Contribution | No | No |

   `setup.py` passes the abbreviations `IRPP`, `INSSPe` and `INSSPr`. The live abbreviations differ because `_upsert_salary_component` never changes the abbreviation of an existing component.
3. Creates the Income Tax Slab **Guinea PIT 2026** (GNF, effective 2025-01-01, same 6 bands). It is a **draft** and is not used by the calculator.
4. Creates the **Guinea Payroll Template** (GNF, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PIT, INSS Pension Employee, AMO Health Employee. Employer contributions: INSS Pension Employer, INSS Family Allowances, Work Injury Insurance, AMO Health Employer.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. Employer components are appended to `deductions` as statistical rows that are not included in the total, because this site's Salary Slip has no employer-contribution table (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Guinea INSS Remittance](../reports/guinea-inss-remittance.md)
- [Guinea PIT Return](../reports/guinea-pit-return.md)

## Edge cases and known limitations

1. **Band table.** `pit_bands` is read and takes priority. The hardcoded brackets (`guinea.py:75-107`) are used only when the table is empty. `tax_free_threshold` sets the annual floor used in the fallback path.
2. **Work injury base.** Work injury insurance is applied to the capped contribution base `min(gross, minimum_wage × 8)`, consistent with pension and AMO. A single, very high gross will not inflate the employer's work injury charge beyond the ceiling.
3. **Three different minimum wages.** The DocType default is 440,000. `setup.py` seeds 550,000 and flags it "CONFIRM-NEEDED" (`setup.py:4267`). The code fallback is 80,000 (`guinea.py:71`), which gives a ceiling of 640,000 if the field is blank. The ceiling therefore depends on which value is stored.
4. **Abbreviations.** The live abbreviations `INPSe_1`/`INPSr_1` do not match `setup.py`. Formulas that reference abbreviations must use the live ones.
5. **Zero PIT.** When PIT is 0, no `PIT` key is returned, so the structure's `PIT` row keeps whatever HRMS computed.
   > **Unverified:** that HRMS value on a real Guinea slip.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
