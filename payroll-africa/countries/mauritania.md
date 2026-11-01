---
title: Mauritania
order: 330
---

Mauritania uses the ouguiya (MRU). `MauritaniaCalculator` (`calculators/mauritania.py`) computes:

- CNSS social security for employee and employer, capped at `cnss_ceiling` (MRU 15,000 a month on this site)
- CNAM health insurance for employee and employer, on uncapped gross
- the ITS income tax, stored on the `PIT` component, using three hardcoded brackets (15 / 25 / 40%) above an MRU 72,000 annual threshold

No employees on this site have `payroll_country` = Mauritania, so the examples come from `payroll_africa.api.calculate_deductions`.

Mauritania statutory rates have been reviewed and are verified correct (CNSS 1 % employee / 15 % employer; CNAM 4 % / 5 %; ITS brackets 15/25/40 %; CNSS ceiling MRU 15,000/month). No code changes are required.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | `min(gross, cnss_ceiling)` | 1% | `cnss_employee_rate` (fallback 1) |
| CNSS Employer | Employer | same base | 15% | `cnss_employer_rate` (fallback 15) |
| CNAM Health Employee | Employee | **uncapped** gross | 4% | `cnam_employee_rate` (fallback 4) |
| CNAM Health Employer | Employer | **uncapped** gross | 5% | `cnam_employer_rate` (fallback 5) |
| PIT (ITS) | Employee | `gross − CNSS Employee − CNAM Health Employee`, × 12 | 0% up to MRU 72,000/yr, then 15/25/40% | none: hardcoded in `_compute_pit` (`mauritania.py:38-48`) |

The ceiling is `cnss_ceiling or 15000` (`mauritania.py:18`).

## Settings

**Mauritania Payroll Settings** is a Single DocType at `/app/mauritania-payroll-settings`. The engine applies Mauritania deductions only when **Enable Payroll Africa** (`enabled`) and **Mauritania** (`enable_mauritania`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Mauritania Payroll Settings form with CNSS, PIT and tax band sections](../images/mauritania-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| CNSS | CNSS Employee Rate | `cnss_employee_rate` | Percent | 1 | 1 | Yes |
| CNSS | CNSS Employer Rate | `cnss_employer_rate` | Percent | 15 | 15 | Yes |
| CNSS | CNSS Ceiling (MRU) | `cnss_ceiling` | Currency | 15,000 | 15,000 | Yes |
| CNSS | CNAM Health Employee Rate | `cnam_employee_rate` | Percent | 4 | 4 | Yes |
| CNSS | CNAM Health Employer Rate | `cnam_employer_rate` | Percent | 5 | 5 | Yes |
| PIT | Tax-Free Threshold (MRU) | `tax_free_threshold` | Currency | 72,000 | 72,000 | Yes |
| Mauritania Tax Bands | Mauritania Tax Bands | `pit_bands` | Table (Mauritania PIT Band) | — | 4 rows | Yes |

No field has a description. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of MRU.

**Mauritania PIT Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 72,000 | 0 |
| 72,001 | 108,000 | 15 |
| 108,001 | 252,000 | 25 |
| 252,001 | 0 | 40 |

The table matches the hardcoded brackets and is the primary source: the calculator reads it first and falls back to the hardcoded brackets when the table is empty. Editing `tax_free_threshold` adjusts the annual threshold used in the fallback path.

## How income tax is computed

1. Taxable pay is `max(gross − CNSS Employee − CNAM Health Employee, 0)` (`mauritania.py:32`).
2. Annual taxable pay is the monthly figure × 12. At MRU 72,000 or less, tax is 0 (`mauritania.py:41`).
3. Tax is charged on each slice: 15% from 72,000 to 108,000, 25% to 252,000, and 40% above that.
4. The monthly ITS is the annual tax ÷ 12. The `PIT` row is returned only when it is above 0.

## Worked examples

These come from `calculate_deductions("Mauritania", gross)` with the live settings.

| Gross (MRU) | CNSS Emp. | CNSS Empr. | CNAM Emp. | CNAM Empr. | PIT | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8,000 | 80 | 1,200 | 320 | 400 | 240 | 7,360 | 9,600 |
| 20,000 | 150 | 2,250 | 800 | 1,000 | 2,962.50 | 16,087.50 | 23,250 |
| 60,000 | 150 | 2,250 | 2,400 | 3,000 | 18,030 | 39,420 | 65,250 |

- **8,000:** taxable 7,600, which is 91,200/yr. 19,200 × 15% = 2,880, and 2,880 ÷ 12 = 240.
- **20,000:** the CNSS base is capped at 15,000. Taxable 19,050 is 228,600/yr. 5,400 + 120,600 × 25% = 35,550, and 35,550 ÷ 12 = 2,962.50.
- **60,000:** taxable 57,450, which is 689,400/yr. 5,400 + 36,000 + 437,400 × 40% = 216,360, and 216,360 ÷ 12 = 18,030.

## Salary structure and components created by setup

`setup_mauritania()` (`setup.py:3245`) runs four steps:

1. `_create_mauritania_settings()` seeds the values above. It skips if bands already exist.
2. `_create_mauritania_salary_components()` creates the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PIT | PIT | Deduction | No (variable based on taxable salary) | No |
   | CNSS Employee | CNSSe | Deduction | Yes | No |
   | CNSS Employer | CNSSr | Employer Contribution | No | Yes / Yes |
   | CNAM Health Employee | CNAMe | Deduction | Yes | No |
   | CNAM Health Employer | CNAMr | Employer Contribution | No | No |

   `PIT`, `CNSS Employee` and `CNSS Employer` are shared by name with other countries, such as [Togo](togo.md).
3. `_create_mauritania_income_tax_slab()` creates **Mauritania ITS 2026** (MRU, effective 2025-01-01). It is a **draft** and is not used by the calculator.
4. `_create_salary_structure()` creates the **Mauritania Payroll Template** (MRU, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PIT, CNSS Employee, CNAM Health Employee. Employer contributions: CNSS Employer, CNAM Health Employer.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. Employer components are appended to `deductions` as statistical rows that are not included in the total (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Mauritania CNSS Remittance](../reports/mauritania-cnss-remittance.md)
- [Mauritania PIT Return](../reports/mauritania-pit-return.md)

## Edge cases and known limitations

1. **Band table.** `pit_bands` is read and takes priority. The hardcoded brackets are used only when the table is empty. `tax_free_threshold` sets the annual floor used in the fallback path.
2. **CNAM is uncapped.** `mauritania.py:26-27` uses `gross`, while CNSS is capped. This matches the code comment "CNAM Health (uncapped)".
3. **Zero PIT.** When PIT is 0, no `PIT` key is returned, so the structure's `PIT` row keeps whatever HRMS computed for that row.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
