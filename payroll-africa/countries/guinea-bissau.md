---
title: Guinea-Bissau
order: 240
---

Guinea-Bissau uses the West African CFA franc (XOF). `GuineaBissauCalculator` (`calculators/guinea_bissau.py`) computes INSS social security (employee and employer) and the IRPS income tax, which is stored on the `PIT` component. The INSS base is gross pay capped at `inss_ceiling` when non-zero, or `minimum_wage × 8` otherwise (XOF 360,000 with the live minimum wage of 45,000 and `inss_ceiling` = 0). IRPS is worked out on annualised taxable pay using `pit_bands` (nine brackets from 1% to 20%), falling back to hardcoded brackets when the table is empty. No employees on this site have `payroll_country` = Guinea-Bissau, so the examples come from `payroll_africa.api.calculate_deductions`.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| INSS Employee | Employee | `min(gross, minimum_wage × 8)` | 8% | `inss_employee_rate` (fallback 8) |
| INSS Employer | Employer | same base | 14% | `inss_employer_rate` (fallback 14) |
| PIT (IRPS) | Employee | `gross − INSS Employee`, × 12 | 1% from XOF 0, rising to 20% | none: hardcoded in `_compute_pit` (`guinea_bissau.py:30-41`) |

The ceiling is `(minimum_wage or 45000) × 8` (`guinea_bissau.py:15-17`).

## Settings

**Guinea-Bissau Payroll Settings** is a Single DocType at `/app/guinea-bissau-payroll-settings`. The engine applies Guinea-Bissau deductions only when **Enable Payroll Africa** (`enabled`) and **Guinea-Bissau** (`enable_guinea_bissau`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Guinea-Bissau Payroll Settings form with INSS, IRPS and tax band sections](../images/guinea-bissau-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| INSS | INSS Employee Rate | `inss_employee_rate` | Percent | 8 | 8 | Yes |
| INSS | INSS Employer Rate | `inss_employer_rate` | Percent | 14 | 14 | Yes |
| INSS | INSS Ceiling (XOF) | `inss_ceiling` | Currency | 0 | 0 | Yes (when non-zero, overrides `minimum_wage × 8`; live = 0 → effective ceiling = XOF 360,000) |
| INSS | Minimum Wage (XOF) | `minimum_wage` | Currency | 45,000 | 45,000 | Yes (ceiling = × 8) |
| IRPS | Tax-Free Threshold (XOF) | `tax_free_threshold` | Currency | 0 | 0 | No (first bracket applies from XOF 0; threshold is baked into the bands) |
| Guinea-Bissau Tax Bands | Guinea-Bissau Tax Bands | `pit_bands` | Table (Guinea-Bissau IRPS Band) | — | 9 rows | Yes |

No field has a description. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of XOF.

**Guinea-Bissau IRPS Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 500,000 | 1 |
| 500,000 | 1,000,000 | 6 |
| 1,000,000 | 2,500,000 | 8 |
| 2,500,000 | 3,600,000 | 10 |
| 3,600,000 | 4,806,000 | 12 |
| 4,806,000 | 9,000,000 | 14 |
| 9,000,000 | 13,200,000 | 16 |
| 13,200,000 | 18,000,000 | 18 |
| 18,000,000 | 0 | 20 |

The table is the primary source: the calculator reads it first and falls back to the hardcoded brackets when the table is empty. There is no zero-rate first band: IRPS starts at 1% from the first franc. Editing the table rows changes the actual tax computed.

## How income tax is computed

1. Taxable pay is `max(gross − INSS Employee, 0)` (`guinea_bissau.py:24`). It uses the uncapped gross.
2. Annual taxable pay is the monthly figure × 12. There is no tax-free threshold.
3. Tax is charged on each slice: 1% up to 500,000, 6% to 1,000,000, 8% to 2,500,000, 10% to 3,600,000, 12% to 4,806,000, 14% to 9,000,000, 16% to 13,200,000, 18% to 18,000,000, and 20% above that.
4. The monthly IRPS is the annual tax ÷ 12. The `PIT` row is returned only when it is above 0, which is true for any positive pay.

## Worked examples

These come from `calculate_deductions("Guinea-Bissau", gross)` with the live settings (8% / 14%, ceiling 360,000).

| Gross (XOF) | INSS Emp. | INSS Empr. | PIT | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|
| 50,000 | 4,000 | 7,000 | 676.67 | 45,323.33 | 57,000 |
| 200,000 | 16,000 | 28,000 | 10,970 | 173,030 | 228,000 |
| 600,000 | 28,800 | 50,400 | 58,041.33 | 513,158.67 | 650,400 |

- **50,000:** taxable 46,000, which is 552,000/yr. 5,000 + 52,000 × 6% = 8,120, and 8,120 ÷ 12 = 676.67.
- **200,000:** taxable 184,000, which is 2,208,000/yr. 5,000 + 30,000 + 1,208,000 × 8% = 131,640, and 131,640 ÷ 12 = 10,970.
- **600,000:** the INSS base is capped at 360,000. Taxable 571,200 is 6,854,400/yr. 5,000 + 30,000 + 120,000 + 110,000 + 144,720 + 2,048,400 × 14% = 696,496, and 696,496 ÷ 12 = 58,041.33.

## Salary structure and components created by setup

`setup_guinea_bissau()` (`setup.py:4293`) does four things:

1. Runs `_create_guinea_bissau_settings()`, which skips if bands already exist.
2. Upserts the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PIT | PIT | Deduction | No (variable based on taxable salary) | No |
   | INSS Employee | INSSe | Deduction | Yes | No |
   | INSS Employer | INSSr | Employer Contribution | No | No |

   `PIT`, `INSS Employee` and `INSS Employer` are shared by name with other countries. `setup.py` passes the abbreviation `IRPS` for PIT, but the existing `PIT` keeps its abbreviation.
3. Creates **Guinea-Bissau IRPS 2026** (XOF, effective 2025-01-01, same 9 bands). It is a **draft** and is not used by the calculator.
4. Creates the **Guinea-Bissau Payroll Template** (XOF, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PIT, INSS Employee. Employer contributions: INSS Employer.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. INSS Employer is appended to `deductions` as a statistical row that is not included in the total (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Guinea-Bissau INSS Remittance](../reports/guinea-bissau-inss-remittance.md)
- [Guinea-Bissau IRPS Return](../reports/guinea-bissau-irps-return.md)

## Edge cases and known limitations

1. **INSS ceiling logic.** When `inss_ceiling` is 0 (the live default), the ceiling is `minimum_wage × 8`. Setting `inss_ceiling` to a positive value overrides this (`guinea_bissau.py:15-16`).
2. **No tax-free threshold.** IRPS starts at 1% from XOF 0; there is no exempt first band. `tax_free_threshold` is not used. The bands table drives the full computation.
   > **Unverified:** whether the statutory scale has an exempt band.


## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
