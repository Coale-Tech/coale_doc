---
title: Central African Republic
order: 50
---

The Central African Republic (CAR) is supported by `CentralAfricanRepublicCalculator` (`calculators/central_african_republic.py`) and paid in Central African CFA francs (XAF). The calculator works out CNSS employee and employer contributions on pay capped at eight times the monthly minimum wage. It then applies progressive PIT to annualised pay after the employee CNSS. Setup seeds **Central African Republic Payroll Settings** only. The site has no CAR company or employees, so the examples come from the calculator API.

The registry key is `Central African Republic` (`engine/registry.py:43`) and the enable flag is `enable_central_african_republic` (`boot.py:46`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | min(gross, `minimum_wage` × 8) | `cnss_employee_rate` or 3% | `cnss_employee_rate`, `minimum_wage` |
| CNSS Employer | Employer | min(gross, `minimum_wage` × 8) | `cnss_employer_rate` or 19% | `cnss_employer_rate`, `minimum_wage` |
| PIT | Employee | (gross − CNSS Employee) × 12 | Hardcoded annual brackets 10% / 20% / 30% above 600,000 | None |

With the live minimum wage of 50,000, the CNSS ceiling is 400,000 a month.

## Settings

**Central African Republic Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/central-african-republic-payroll-settings`.

![Central African Republic Payroll Settings form](../images/central-african-republic-01-settings.png)

The form's Currency fields show the site default currency symbol (`Sh`), but the values are XAF.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | No code reads this field. The switch that takes effect is **Payroll Africa Settings > Enable Central African Republic** (`enable_central_african_republic`). |
| **CNSS** section | | | | | |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 3 | 3 | — |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 14 | 19 | — |
| CNSS Ceiling (XAF) | `cnss_ceiling` | Currency | 0 | 600,000 | The calculator does not read it; the ceiling is `minimum_wage` × 8. |
| Monthly Minimum Wage (XAF) | `minimum_wage` | Currency | 50000 | 50,000 | Ceiling = this × 8. |
| **PIT** section | | | | | |
| Tax-Free Threshold (XAF) | `pit_threshold` | Currency | 0 | 0 | Not read by the calculator. |
| **Central African Republic Tax Bands** section | | | | | |
| Central African Republic Tax Bands | `pit_bands` | Table (CAR PIT Band) | — | 4 rows | Not read by the calculator. |

**CAR PIT Band** has three columns, all required: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:2945-2950`) match the live table:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 600,000 | 0 |
| 600,001 | 1,800,000 | 10 |
| 1,800,001 | 3,600,000 | 20 |
| 3,600,001 | 0 (no limit) | 30 |

These are annual amounts. They match the brackets hardcoded in the calculator, but the calculator does not read the table.

## How income tax is computed

`compute()` (`calculators/central_african_republic.py:12-28`):

1. Ceiling = (`minimum_wage` or 50,000) × 8; base = min(gross, ceiling) (lines 15-17).
2. CNSS Employee = base × (`cnss_employee_rate` or 3)/100; CNSS Employer = base × (`cnss_employer_rate` or 19)/100 (lines 19-22).
3. Taxable = max(gross − CNSS Employee, 0).

`_compute_pit(taxable)` (lines 30-40):

1. Annual = taxable × 12. If annual ≤ 600,000, PIT = 0.
2. The hardcoded brackets are 600,000–1,800,000 at 10%, 1,800,000–3,600,000 at 20%, and above 3,600,000 at 30%.
3. Monthly PIT = annual tax / 12. A PIT row is emitted only if the result is above 0.

## Worked examples

These come from `payroll_africa.api.calculate_deductions(country="Central African Republic", gross_pay=…)` on the site. The live settings are employee 3%, employer 19% and minimum wage 50,000, which gives a ceiling of 400,000.

| Gross (XAF) | CNSS Employee | CNSS Employer | PIT | Net pay | Cost to company |
|---|---|---|---|---|---|
| 40,000 | 1,200 | 7,600 | none | 38,800 | 47,600 |
| 100,000 | 3,000 | 19,000 | 4,700 | 92,300 | 119,000 |
| 300,000 | 9,000 | 57,000 | 38,200 | 252,800 | 357,000 |
| 600,000 | 12,000 (base capped at 400,000) | 76,000 | 126,400 | 461,600 | 676,000 |

Worked PIT at 300,000:

- Taxable is 291,000, or 3,492,000 a year.
- Tax = 1,200,000 × 10% + (3,492,000 − 1,800,000) × 20% = 120,000 + 338,400 = 458,400.
- Monthly PIT = 458,400 / 12 = **38,200**.

## Salary structure and components created by setup

`setup_central_african_republic()` (`setup.py:2929-2931`) only calls `_create_central_african_republic_settings()` (`setup.py:2934-2954`). That function seeds the values above when `pit_bands` is empty. It creates no components, no Income Tax Slab and no salary structure.

The components the calculator writes to already exist on this site, created by other countries' setup:

- **CNSS Employee**: Deduction, abbr CNSSe, exempt from income tax.
- **CNSS Employer**: Employer Contribution, abbr CNSSr.
- **PIT**: Deduction.

Build a CAR salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [CAR CNSS Remittance](../reports/car-cnss-remittance.md)
- [CAR PIT Return](../reports/car-pit-return.md)

## Edge cases and known limitations

1. **`cnss_ceiling` is ignored.** The ceiling is always `minimum_wage` × 8 (`central_african_republic.py:15-17`).
   - Expected: the 600,000 entered in **CNSS Ceiling (XAF)** applies.
   - Actual: 400,000 applies.
   - Change **Monthly Minimum Wage (XAF)** to move the ceiling.
2. **`pit_bands` and `pit_threshold` are ignored.** The brackets are hardcoded (`central_african_republic.py:33-36`), so editing the table has no effect.
3. **Employer rate default mismatch.** The DocType JSON default is 14%, but setup and the code fallback use 19%, and the module docstring says "~15%" (`central_african_republic.py:4`). A settings record created from JSON defaults without setup would charge 14%.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
