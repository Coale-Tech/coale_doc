---
title: Togo
order: 500
---

Togo uses the West African CFA franc (XOF). `TogoCalculator` (`calculators/togo.py`) computes CNSS social security (employee and employer), INAM health insurance (employee and employer) and the IRPP income tax (stored on the `PIT` component). CNSS and INAM share one contribution base, which is gross pay capped at `cnss_ceiling` (XOF 500,000 on this site). IRPP is worked out on annualised taxable pay using eight hardcoded brackets from 0% to 35%. The site has no employees with `payroll_country` = Togo, so there are no Togo salary slips. The worked examples below come from `payroll_africa.api.calculate_deductions`.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | `min(gross, cnss_ceiling)` | 4% | `cnss_employee_rate` (code fallback 4) |
| CNSS Employer | Employer | `min(gross, cnss_ceiling)` | 17.5% | `cnss_employer_rate` (code fallback 17.5) |
| INAM Employee | Employee | `min(gross, cnss_ceiling)` | 5% | `inam_employee_rate` (code fallback 5) |
| INAM Employer | Employer | `min(gross, cnss_ceiling)` | 5% | `inam_employer_rate` (code fallback 5) |
| PIT (IRPP) | Employee | `gross − CNSS Employee − INAM Employee`, × 12 | 0% up to XOF 900,000/yr, then 3–35% | none: brackets hardcoded in `_compute_pit` (`togo.py:57-81`) |

The ceiling is `cnss_ceiling or 500000` (`togo.py:54`), so a value of 0 also means 500,000.

## Settings

**Togo Payroll Settings** is a Single DocType at `/app/togo-payroll-settings`. The engine applies Togo deductions only when two checkboxes are ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md): **Enable Payroll Africa** (`enabled`) and **Togo** (`enable_togo`). The check is in `engine/salary_slip.py:42-57`, and both are ticked on this site. The **Enabled** checkbox on this form is not read by the engine or by the calculator.

![Togo Payroll Settings form with CNSS, INAM, PIT and tax band sections](../images/togo-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| CNSS | CNSS Employee Rate | `cnss_employee_rate` | Percent | 4 | 4 | Yes |
| CNSS | CNSS Employer Rate | `cnss_employer_rate` | Percent | 17.5 | 17.5 | Yes |
| CNSS | CNSS Ceiling (XOF) | `cnss_ceiling` | Currency | 500,000 | 500,000 | Yes (caps CNSS and INAM) |
| CNSS | Monthly Minimum Wage (XOF) | `minimum_wage` | Currency | 52,955 | 52,500 | No |
| INAM (Health) | INAM Employee Rate | `inam_employee_rate` | Percent | 5 | 5 | Yes |
| INAM (Health) | INAM Employer Rate | `inam_employer_rate` | Percent | 5 | 5 | Yes |
| PIT | Tax-Free Threshold (XOF) | `pit_threshold` | Currency | 900,000 | 900,000 | Yes |
| Togo Tax Bands | Togo Tax Bands | `pit_bands` | Table (Togo PIT Band) | — | 8 rows | Yes |

None of these fields has a description in the DocType. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of XOF.

**Togo PIT Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no upper limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 900,000 | 0 |
| 900,001 | 3,000,000 | 3 |
| 3,000,001 | 6,000,000 | 10 |
| 6,000,001 | 9,000,000 | 15 |
| 9,000,001 | 12,000,000 | 20 |
| 12,000,001 | 15,000,000 | 25 |
| 15,000,001 | 20,000,000 | 30 |
| 20,000,001 | 0 | 35 |

The table matches the hardcoded brackets and is the primary source: the calculator reads it first and falls back to the hardcoded brackets when the table is empty. Editing `pit_threshold` adjusts the annual threshold used in the fallback path.

## How income tax is computed

1. Taxable pay is `max(gross − CNSS Employee − INAM Employee, 0)` (`togo.py:44`).
2. Annual taxable pay is the monthly figure × 12. If it is XOF 900,000 or less, IRPP is 0 (`togo.py:61-63`).
3. Tax is charged on each slice above 900,000: 3% to 3,000,000, 10% to 6,000,000, 15% to 9,000,000, 20% to 12,000,000, 25% to 15,000,000, 30% to 20,000,000, and 35% above that.
4. The monthly IRPP is the annual tax ÷ 12. The `PIT` row is returned only when this is above 0 (`togo.py:46`).

There are no reliefs, family quotients or allowances. Taxable pay uses the uncapped gross, while CNSS and INAM are capped.

## Worked examples

These come from `calculate_deductions("Togo", gross)` with the live settings (CNSS 4%/17.5%, INAM 5%/5%, ceiling 500,000).

| Gross (XOF) | CNSS Emp. | CNSS Empr. | INAM Emp. | INAM Empr. | PIT | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 100,000 | 4,000 | 17,500 | 5,000 | 5,000 | 480 | 90,520 | 122,500 |
| 300,000 | 12,000 | 52,500 | 15,000 | 15,000 | 7,550 | 265,450 | 367,500 |
| 700,000 | 20,000 | 87,500 | 25,000 | 25,000 | 53,500 | 601,500 | 812,500 |

- **100,000:** taxable 91,000, which is 1,092,000/yr. (1,092,000 − 900,000) × 3% = 5,760, and 5,760 ÷ 12 = 480.
- **300,000:** taxable 273,000, which is 3,276,000/yr. 2,100,000 × 3% + 276,000 × 10% = 90,600, and 90,600 ÷ 12 = 7,550.
- **700,000:** the base is capped at 500,000. Taxable is 655,000, which is 7,860,000/yr. 63,000 + 300,000 + 1,860,000 × 15% = 642,000, and 642,000 ÷ 12 = 53,500.

## Salary structure and components created by setup

`setup_togo()` (`setup.py:4072`) runs these steps in order:

1. `_create_togo_settings()` seeds the values above. It returns early if `pit_bands` already has rows, so re-running setup does not overwrite rates you have edited.
2. `_create_togo_salary_components()` creates the components through `_upsert_salary_component`. If a component of the same name already exists, it updates only `type`, `statistical_component` and `do_not_include_in_total`. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PIT | PIT | Deduction | No (variable based on taxable salary) | No |
   | CNSS Employee | CNSSe | Deduction | Yes | No |
   | CNSS Employer | CNSSr | Employer Contribution | No | Yes / Yes |
   | INAM Employee | INAMe | Deduction | Yes | No |
   | INAM Employer | INAMr | Employer Contribution | No | No / No |

   `PIT` is shared with other countries, so its abbreviation stays `PIT` even though Togo's setup passes `IRPP`.
3. `_create_togo_income_tax_slab()` creates the Income Tax Slab **Togo IRPP 2026** (XOF, effective 2025-01-01, same 8 bands). It is a **draft** (docstatus 0), and the calculator does not use it.
4. `_create_salary_structure()` creates the **Togo Payroll Template** (XOF, Monthly, active, **draft**) for the default company. Earnings: Basic Salary, with formula `base`. Deductions: PIT, CNSS Employee, INAM Employee. Employer contributions: CNSS Employer, INAM Employer.

At slip time, the Salary Slip override (`hooks.py` `override_doctype_class` → `PayrollAfricaSalarySlip`) runs `apply_regional_deductions`. It overwrites the amount of each matching deduction row. This site's Salary Slip has no employer-contribution table, so employer components are appended to `deductions` with `statistical_component = 1` and `do_not_include_in_total = 1` (`engine/salary_slip.py:83-121`), and they do not reduce net pay. To use the template, submit it and then assign it to employees whose `payroll_country` is Togo. See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Togo CNSS Remittance](../reports/togo-cnss-remittance.md)
- [Togo PIT Return](../reports/togo-pit-return.md)

## Edge cases and known limitations

1. **Band table.** `pit_bands` is read and takes priority. The hardcoded brackets (`togo.py:62-73`) are used only when the table is empty. `pit_threshold` sets the annual floor used in the fallback path.
2. **Employer rate default mismatch.** The DocType default for `cnss_employer_rate` is 16, while the code fallback (`togo.py:32`) and `setup.py` use 17.5. A freshly created settings record shows 16 and uses 16. The fallback applies only when the value is 0 or blank.
3. **CNSS ceiling cannot be removed.** The code treats `cnss_ceiling` = 0 as 500,000 (`togo.py:54`), so there is always an effective ceiling of XOF 500,000. Enter a positive value to apply a different ceiling.
4. **Minimum wage mismatch.** The DocType default is 52,955 and `setup.py` seeds 52,500. The field is not used.
5. **Top rate.** The docstring (`togo.py:7`) says "Progressive 0-40%", but the code's top rate is 35%.
6. **The README omits INAM.** The app's `README.md` lists Togo as "CNSS (Employee + Employer), PIT/IRPP", but the calculator also deducts INAM at 5% + 5%.
7. **Zero PIT.** When IRPP is 0, the calculator returns no `PIT` key, so the engine leaves the structure's `PIT` row as HRMS computed it.
   > **Unverified:** what HRMS puts in that row for a Togo slip whose assignment has no Income Tax Slab. No Togo slip exists to check.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
