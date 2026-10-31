---
title: Gambia
order: 210
---

The Gambia uses the dalasi (GMD). `GambiaCalculator` (`calculators/gambia.py`) computes SSHFC (Social Security and Housing Finance Corporation) contributions for employee and employer, plus personal income tax (`PIT`). SSHFC is charged on gross pay capped at `sshfc_ceiling`, which is GMD 25,000 on this site. PIT is worked out on annualised taxable pay using hardcoded brackets from 10% to 35% above a GMD 7,500 threshold. No employees on this site have `payroll_country` = Gambia, so the examples come from `payroll_africa.api.calculate_deductions`.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| SSHFC Employee | Employee | `min(gross, sshfc_ceiling)` | 5% | `sshfc_employee_rate` (fallback 5) |
| SSHFC Employer | Employer | same base | 10% | `sshfc_employer_rate` (fallback 10) |
| PIT | Employee | `gross − SSHFC Employee`, × 12 | 0% up to GMD 7,500/yr, then 10/15/20/25/35% | none: hardcoded in `_compute_pit` (`gambia.py:28-38`) |

The ceiling is `sshfc_ceiling or 25000` (`gambia.py:14`), so 0 also means 25,000.

## Settings

**Gambia Payroll Settings** is a Single DocType at `/app/gambia-payroll-settings`. The engine applies Gambia deductions only when **Enable Payroll Africa** (`enabled`) and **Gambia** (`enable_gambia`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Gambia Payroll Settings form with SSHFC, PIT and tax band sections](../images/gambia-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| SSHFC Provident Fund | SSHFC Employee Rate | `sshfc_employee_rate` | Percent | 5 | 5 | Yes |
| SSHFC Provident Fund | SSHFC Employer Rate | `sshfc_employer_rate` | Percent | 10 | 10 | Yes |
| SSHFC Provident Fund | SSHFC Ceiling (GMD) | `sshfc_ceiling` | Currency | 0 | 25,000 | Yes |
| PIT | Tax-Free Threshold (GMD) | `tax_free_threshold` | Currency | 0 | 7,500 | No |
| Gambia Tax Bands | Gambia Tax Bands | `pit_bands` | Table (Gambia PIT Band) | — | 6 rows | No |

No field has a description. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of GMD.

**Gambia PIT Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 7,500 | 0 |
| 7,501 | 17,500 | 10 |
| 17,501 | 27,500 | 15 |
| 27,501 | 37,500 | 20 |
| 37,501 | 47,500 | 25 |
| 47,501 | 0 | 35 |

The table matches the code but is not read. Editing it, or `tax_free_threshold`, has no effect.

## How income tax is computed

1. Taxable pay is `max(gross − SSHFC Employee, 0)` (`gambia.py:22`). It uses the uncapped gross.
2. Annual taxable pay is the monthly figure × 12. At GMD 7,500 or less, PIT is 0 (`gambia.py:31`).
3. Tax is charged on each slice: 10% from 7,500 to 17,500, 15% to 27,500, 20% to 37,500, 25% to 47,500, and 35% above that.
4. The monthly PIT is the annual tax ÷ 12. The `PIT` row is returned only when it is above 0.

## Worked examples

These come from `calculate_deductions("Gambia", gross)` with the live settings (5% / 10%, ceiling 25,000).

| Gross (GMD) | SSHFC Emp. | SSHFC Empr. | PIT | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|
| 5,000 | 250 | 500 | 860.42 | 3,889.58 | 5,500 |
| 15,000 | 750 | 1,500 | 4,185.42 | 10,064.58 | 16,500 |
| 50,000 | 1,250 | 2,500 | 16,260.42 | 32,489.58 | 52,500 |

- **5,000:** taxable 4,750, which is 57,000/yr. 1,000 + 1,500 + 2,000 + 2,500 + 9,500 × 35% = 10,325, and 10,325 ÷ 12 = 860.42.
- **15,000:** taxable 14,250, which is 171,000/yr. 7,000 + 123,500 × 35% = 50,225, and 50,225 ÷ 12 = 4,185.42.
- **50,000:** the SSHFC base is capped at 25,000. Taxable 48,750 is 585,000/yr. 7,000 + 537,500 × 35% = 195,125, and 195,125 ÷ 12 = 16,260.42.

## Salary structure and components created by setup

`setup_gambia()` (`setup.py:3587`) runs four steps:

1. `_create_gambia_settings()` seeds the values above. It skips if bands already exist.
2. `_create_gambia_salary_components()` creates the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PIT | PIT | Deduction | No (variable based on taxable salary) | No |
   | SSHFC Employee | SSHFCe | Deduction | Yes | No |
   | SSHFC Employer | SSHFCr | Employer Contribution | No | No |

3. `_create_gambia_income_tax_slab()` creates **Gambia PIT 2026** (GMD, effective 2025-01-01). It is a **draft** and is not used by the calculator.
4. `_create_salary_structure()` creates the **Gambia Payroll Template** (GMD, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PIT, SSHFC Employee. Employer contributions: SSHFC Employer.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. SSHFC Employer is appended to `deductions` as a statistical row that is not included in the total (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Gambia SSHFC Remittance](../reports/gambia-sshfc-remittance.md)
- [Gambia PIT Return](../reports/gambia-pit-return.md)

## Edge cases and known limitations

1. **Top rate.** The module docstring (`gambia.py:5`) says "PIT: Progressive 0-25%", but the code charges 35% above GMD 47,500 a year (`gambia.py:34`).
   > **Unverified:** the statutory top rate.
2. **Ceiling default mismatch.** The DocType default for `sshfc_ceiling` is 0, but the code treats 0 as 25,000 (`gambia.py:14`), so SSHFC cannot be uncapped.
3. **The band table and threshold are ignored.** `pit_bands` and `tax_free_threshold` are never read.
4. **Zero PIT.** When PIT is 0, no `PIT` key is returned, so the structure's `PIT` row keeps whatever HRMS computed.
   > **Unverified:** that HRMS value on a real slip.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
