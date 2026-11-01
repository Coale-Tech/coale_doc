---
title: Sierra Leone
order: 440
---

Sierra Leone uses the leone (SLE). `SierraLeoneCalculator` (`calculators/sierra_leone.py`) computes NASSIT social security (employee and employer) and PAYE income tax. On this site NASSIT is charged on uncapped gross, because the seeded `nassit_ceiling` is 0. PAYE is worked out on annualised taxable pay using `paye_bands` (bands from 15% to 30%) above an SLE 6,000 annual threshold. No employees on this site have `payroll_country` = Sierra Leone, so the examples come from `payroll_africa.api.calculate_deductions`.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| NASSIT Employee | Employee | gross, or `min(gross, nassit_ceiling)` when the ceiling is above 0 | 5% | `nassit_employee_rate` (fallback 5) |
| NASSIT Employer | Employer | same base | 10% | `nassit_employer_rate` (fallback 10) |
| PAYE | Employee | `gross − NASSIT Employee`, × 12 | 0% up to SLE 6,000/yr, then 15/20/25/30% | none: hardcoded in `_compute_paye` (`sierra_leone.py:47-76`) |

## Settings

**Sierra Leone Payroll Settings** is a Single DocType at `/app/sierra-leone-payroll-settings`. The engine applies Sierra Leone deductions only when **Enable Payroll Africa** (`enabled`) and **Sierra Leone** (`enable_sierra_leone`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Sierra Leone Payroll Settings form with PAYE, NASSIT and tax band sections](../images/sierra-leone-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| PAYE | Tax-Free Threshold (SLE) | `tax_free_threshold` | Currency | 6,000 | 6,000 | Yes |
| NASSIT | NASSIT Employee Rate | `nassit_employee_rate` | Percent | 5 | 5 | Yes |
| NASSIT | NASSIT Employer Rate | `nassit_employer_rate` | Percent | 10 | 10 | Yes |
| NASSIT | NASSIT Ceiling (SLE) | `nassit_ceiling` | Currency | 0 | 0 | Yes (0 = no cap) |
| Sierra Leone Tax Bands | Sierra Leone Tax Bands | `paye_bands` | Table (Sierra Leone PAYE Band) | — | 5 rows | Yes |

No field has a description. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of SLE.

**Sierra Leone PAYE Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 6,000 | 0 |
| 6,001 | 12,000 | 15 |
| 12,001 | 18,000 | 20 |
| 18,001 | 24,000 | 25 |
| 24,001 | 0 | 30 |

The table matches the hardcoded brackets and is the primary source: the calculator reads it first and falls back to the hardcoded brackets when the table is empty. Editing `tax_free_threshold` adjusts the annual threshold used in the fallback path.

## How income tax is computed

1. Taxable pay is `max(gross − NASSIT Employee, 0)` (`sierra_leone.py:32`).
2. Annual taxable pay is the monthly figure × 12. At SLE 6,000 or less, PAYE is 0 (`sierra_leone.py:59-60`).
3. Tax is charged on each slice: 15% from 6,000 to 12,000, 20% to 18,000, 25% to 24,000, and 30% above that.
4. The monthly PAYE is the annual tax ÷ 12. The `PAYE` row is returned only when it is above 0.

Every annual income above SLE 24,000 (SLE 2,000 a month) is taxed at 30% at the margin.

## Worked examples

These come from `calculate_deductions("Sierra Leone", gross)` with the live settings (5% / 10%, no ceiling, threshold SLE 6,000).

| Gross (SLE) | NASSIT Emp. | NASSIT Empr. | PAYE | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|
| 1,000 | 50 | 100 | 67.50 | 882.50 | 1,100 |
| 5,000 | 250 | 500 | 1,125 | 3,625 | 5,500 |
| 20,000 | 1,000 | 2,000 | 5,400 | 13,600 | 22,000 |

- **1,000:** taxable 950, which is 11,400/yr. 5,400 × 15% = 810, and 810 ÷ 12 = 67.50.
- **5,000:** taxable 4,750, which is 57,000/yr. 900 + 1,200 + 1,500 + 33,000 × 30% = 13,500, and 13,500 ÷ 12 = 1,125.
- **20,000:** taxable 19,000, which is 228,000/yr. 3,600 + 204,000 × 30% = 64,800, and 64,800 ÷ 12 = 5,400.

## Salary structure and components created by setup

`setup_sierra_leone()` (`setup.py:3485`) runs four steps:

1. `_create_sierra_leone_settings()` seeds the values above, including `nassit_ceiling = 0` (`setup.py:3503`). It skips if bands already exist.
2. `_create_sierra_leone_salary_components()` creates the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PAYE | PAYE | Deduction | No (variable based on taxable salary) | No |
   | NASSIT Employee | NASSITe | Deduction | Yes | No |
   | NASSIT Employer | NASSITr | Employer Contribution | No | No |

3. `_create_sierra_leone_income_tax_slab()` creates **Sierra Leone PAYE 2026** (SLE, effective 2025-01-01, same 5 bands). It is a **draft** and is not used by the calculator.
4. `_create_salary_structure()` creates the **Sierra Leone Payroll Template** (SLE, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PAYE, NASSIT Employee. Employer contributions: NASSIT Employer.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. NASSIT Employer is appended to `deductions` as a statistical row that is not included in the total (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Sierra Leone NASSIT Remittance](../reports/sierra-leone-nassit-remittance.md)
- [Sierra Leone PAYE Return](../reports/sierra-leone-paye-return.md)

## Edge cases and known limitations

1. **The PAYE scale does not match the docstring.**
   - The module docstring (`sierra_leone.py:6`) gives an annual threshold of SLE 36,000,000 (3,000,000 a month).
   - The `_compute_paye` docstring (`sierra_leone.py:50-54`) lists four bands: 0 / 15 / 20 / 30%, with cut-offs at 36M, 60M and 120M.
   - The code (`sierra_leone.py:59-68`) uses a 6,000 threshold and four rated bands (15 / 20 / 25 / 30%) at 6k, 12k, 18k and 24k.

   Expected: one consistent scale. Actual: almost every salary is taxed at the 30% top rate.
   > **Unverified:** which scale is statutory after the 2022 leone redenomination.

1. **NASSIT ceiling of 0 means uncapped.** When `nassit_ceiling` is 0, the code applies 5% to the full gross. This is the live configuration. If you need a ceiling, enter a positive value.
2. **Band table.** `paye_bands` is read and takes priority. The hardcoded brackets are used only when the table is empty. `tax_free_threshold` sets the annual floor used in the fallback path.
4. **Zero PAYE.** When PAYE is 0, no `PAYE` key is returned, so the structure's `PAYE` row keeps whatever HRMS computed.
   > **Unverified:** that HRMS value on a real slip.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
