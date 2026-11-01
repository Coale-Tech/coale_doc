---
title: Liberia
order: 280
---

Liberia uses the Liberian dollar (LRD). `LiberiaCalculator` (`calculators/liberia.py`) computes NASSCorp social security (employee and employer) and PAYE income tax. NASSCorp is charged on uncapped gross on this site, because the seeded `nasscorp_ceiling` is 0. PAYE is worked out on annualised taxable pay using `paye_bands` (3 bands: 5 / 15 / 25%) above an LRD 70,000 annual threshold. No employees on this site have `payroll_country` = Liberia, so the examples come from `payroll_africa.api.calculate_deductions`.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| NASSCorp Employee | Employee | gross, or `min(gross, nasscorp_ceiling)` when the ceiling is above 0 | 4% | `nasscorp_employee_rate` (fallback 4) |
| NASSCorp Employer | Employer | same base | 6% | `nasscorp_employer_rate` (fallback 6) |
| PAYE | Employee | `gross − NASSCorp Employee`, × 12 | 0% up to LRD 70,000/yr, then 5/15/25% | none: hardcoded in `_compute_paye` (`liberia.py:47-77`) |

## Settings

**Liberia Payroll Settings** is a Single DocType at `/app/liberia-payroll-settings`. The engine applies Liberia deductions only when **Enable Payroll Africa** (`enabled`) and **Liberia** (`enable_liberia`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Liberia Payroll Settings form with PAYE, NASSCorp and tax band sections](../images/liberia-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| PAYE | Tax-Free Threshold (LRD) | `tax_free_threshold` | Currency | 70,000 | 70,000 | Yes |
| NASSCorp | NASSCorp Employee Rate | `nasscorp_employee_rate` | Percent | 4 | 4 | Yes |
| NASSCorp | NASSCorp Employer Rate | `nasscorp_employer_rate` | Percent | 6 | 6 | Yes |
| NASSCorp | NASSCorp Ceiling (LRD) | `nasscorp_ceiling` | Currency | 0 | 0 | Yes (0 = no cap) |
| Liberia Tax Bands | Liberia Tax Bands | `paye_bands` | Table (Liberia PAYE Band) | — | 4 rows | Yes |

No field has a description. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of LRD.

**Liberia PAYE Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 70,000 | 0 |
| 70,001 | 200,000 | 5 |
| 200,001 | 800,000 | 15 |
| 800,001 | 0 | 25 |

The table matches the hardcoded brackets and is the primary source: the calculator reads it first and falls back to the hardcoded brackets when the table is empty. Editing `tax_free_threshold` adjusts the annual threshold used in the fallback path.

## How income tax is computed

1. Taxable pay is `max(gross − NASSCorp Employee, 0)` (`liberia.py:32`).
2. Annual taxable pay is the monthly figure × 12. At LRD 70,000 or less, PAYE is 0 (`liberia.py:61-62`).
3. Tax is charged on each slice: 5% from 70,000 to 200,000, 15% to 800,000, and 25% above that.
4. The monthly PAYE is the annual tax ÷ 12. The `PAYE` row is returned only when it is above 0.

## Worked examples

These come from `calculate_deductions("Liberia", gross)` with the live settings (4% / 6%, no ceiling).

| Gross (LRD) | NASSCorp Emp. | NASSCorp Empr. | PAYE | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|
| 10,000 | 400 | 600 | 188.33 | 9,411.67 | 10,600 |
| 80,000 | 3,200 | 4,800 | 10,575 | 66,225 | 84,800 |
| 300,000 | 12,000 | 18,000 | 63,375 | 224,625 | 318,000 |

- **10,000:** taxable 9,600, which is 115,200/yr. 45,200 × 5% = 2,260, and 2,260 ÷ 12 = 188.33.
- **80,000:** taxable 76,800, which is 921,600/yr. 6,500 + 90,000 + 121,600 × 25% = 126,900, and 126,900 ÷ 12 = 10,575.
- **300,000:** taxable 288,000, which is 3,456,000/yr. 6,500 + 90,000 + 2,656,000 × 25% = 760,500, and 760,500 ÷ 12 = 63,375.

## Salary structure and components created by setup

`setup_liberia()` (`setup.py:3537`) runs four steps:

1. `_create_liberia_settings()` seeds the values above, including `nasscorp_ceiling = 0` (`setup.py:3555`). It skips if bands already exist.
2. `_create_liberia_salary_components()` creates the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PAYE | PAYE | Deduction | No (variable based on taxable salary) | No |
   | NASSCorp Employee | NASSCPe | Deduction | Yes | No |
   | NASSCorp Employer | NASCPr | Employer Contribution | No | No |

3. `_create_liberia_income_tax_slab()` creates **Liberia PAYE 2026** (LRD, effective 2025-01-01). It is a **draft** and is not used by the calculator.
4. `_create_salary_structure()` creates the **Liberia Payroll Template** (LRD, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PAYE, NASSCorp Employee. Employer contributions: NASSCorp Employer.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. NASSCorp Employer is appended to `deductions` as a statistical row that is not included in the total (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Liberia NASSCorp Remittance](../reports/liberia-nasscorp-remittance.md)
- [Liberia PAYE Return](../reports/liberia-paye-return.md)

## Edge cases and known limitations

1. **The rates do not agree.**

   | Value | Docstring (`liberia.py:4-6`) | DocType default | Code fallback | `setup.py` / live |
   |---|---|---|---|---|
   | Employee rate | 3% | 3 | 4 (`liberia.py:22`) | 4 |
   | Employer rate | 4.75% | 4.75 | 6 (`liberia.py:23`) | 6 |
   | Ceiling | "capped" | 500,000 | none | 0 (uncapped) |
   | PAYE threshold | 72,000 | 0 | 70,000 (`liberia.py:61`) | 70,000 |

   > **Unverified:** which set is statutory.
2. **PAYE bands.** The `_compute_paye` docstring (`liberia.py:50-56`) lists six bands (0 / 5 / 10 / 15 / 20 / 25%). The code has a zero band plus three rated bands (5 / 15 / 25%). Expected: the docstring and the code agree. Actual: they produce different tax.
3. **Band table.** `paye_bands` is read and takes priority. The hardcoded brackets are used only when the table is empty. `tax_free_threshold` sets the annual floor used in the fallback path.
4. **Zero PAYE.** When PAYE is 0, no `PAYE` key is returned, so the structure's `PAYE` row keeps whatever HRMS computed.
   > **Unverified:** that HRMS value on a real slip.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
