---
title: Central African Republic
order: 90
---

The Central African Republic (CAR) is supported by `CentralAfricanRepublicCalculator` (`calculators/central_african_republic.py`) and paid in Central African CFA francs (XAF). The calculator works out CNSS employee and employer contributions on pay capped at `cnss_ceiling` (live: 600,000 XAF) or eight times the monthly minimum wage when no ceiling is set. It then applies progressive PIT to annualised pay after the employee CNSS. Setup seeds **Central African Republic Payroll Settings** only. The site has no CAR company or employees, so the examples come from the calculator API.

The registry key is `Central African Republic` (`engine/registry.py:43`) and the enable flag is `enable_central_african_republic` (`boot.py:46`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | min(gross, `cnss_ceiling` or `minimum_wage` × 8) | `cnss_employee_rate` or 3% | `cnss_employee_rate`, `cnss_ceiling`, `minimum_wage` |
| CNSS Employer | Employer | min(gross, `cnss_ceiling` or `minimum_wage` × 8) | `cnss_employer_rate` or 19% (12% family + 3% risks + 4% pension) | `cnss_employer_rate`, `cnss_ceiling`, `minimum_wage` |
| PIT | Employee | (gross − CNSS Employee) × 12 | `pit_bands` rows if populated; hardcoded annual brackets 10%/20%/30% above 600,000 | `pit_bands` |

With the live `cnss_ceiling` of 600,000, CNSS contributions cap at 600,000 a month.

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
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 19 | 19 | 12% family + 3% occupational risks + 4% old-age pension (Sage 2025 / Africa HR). |
| CNSS Ceiling (XAF) | `cnss_ceiling` | Currency | 600,000 | 600,000 | Legal fixed ceiling (XAF/month). Falls back to `minimum_wage` × 8 when zero or empty. |
| Monthly Minimum Wage (XAF) | `minimum_wage` | Currency | 50000 | 50,000 | Ceiling = this × 8. |
| **PIT** section | | | | | |
| Tax-Free Threshold (XAF) | `pit_threshold` | Currency | 0 | 0 | Not read by the calculator. |
| **Central African Republic Tax Bands** section | | | | | |
| Central African Republic Tax Bands | `pit_bands` | Table (CAR PIT Band) | — | 4 rows | Read when populated. |

**CAR PIT Band** has three columns, all required: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:2945-2950`) match the live table:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 600,000 | 0 |
| 600,001 | 1,800,000 | 10 |
| 1,800,001 | 3,600,000 | 20 |
| 3,600,001 | 0 (no limit) | 30 |

These are annual amounts. They match the brackets hardcoded in the calculator. When `pit_bands` is populated, the table is used; otherwise the hardcoded brackets apply.

## How income tax is computed

`compute()` (`calculators/central_african_republic.py:12-28`):

1. Ceiling: `cnss_ceiling` when non-zero (default and live: 600,000); otherwise (`minimum_wage` or 50,000) × 8.
2. Base = min(gross, ceiling).
3. CNSS Employee = base × (`cnss_employee_rate` or 3)/100; CNSS Employer = base × (`cnss_employer_rate` or 19)/100.
4. Taxable = max(gross − CNSS Employee, 0).

`_compute_pit(taxable)` (lines 30-50):

1. Annual = taxable × 12. If annual ≤ 600,000, PIT = 0.
2. The `pit_bands` table is read when it contains rows (live: four seeded rows). Bands are applied cumulatively. When empty, the hardcoded brackets apply: 600,000–1,800,000 at 10%, 1,800,000–3,600,000 at 20%, above 3,600,000 at 30%.
3. Monthly PIT = annual tax / 12. A PIT row is emitted only if the result is above 0.

## Worked examples

These figures come from `payroll_africa.api.calculate_deductions(country="Central African Republic", gross_pay=…)` on the site. Live settings: employee 3%, employer 19%, `cnss_ceiling` 600,000.

| Gross (XAF) | CNSS Employee | CNSS Employer | PIT | Net pay | Cost to company |
|---|---|---|---|---|---|
| 40,000 | 1,200 | 7,600 | none | 38,800 | 47,600 |
| 100,000 | 3,000 | 19,000 | 4,699.99 | 92,300.01 | 119,000 |
| 300,000 | 9,000 | 57,000 | 38,199.98 | 252,800.02 | 357,000 |
| 600,000 | 18,000 (capped at 600,000) | 114,000 | 124,599.95 | 457,400.05 | 714,000 |

Worked PIT at 600,000:

- CNSS Employee = 18,000 (3% × 600,000, at the ceiling). Taxable = 582,000; annual = 6,984,000.
- From `pit_bands`: 1,200,000 × 10% + 1,800,000 × 20% + (6,984,000 − 3,600,001) × 30% = 120,000 + 360,000 + 1,015,199.70 = **1,495,199.70** annual. Monthly = **124,599.98** (live: **124,599.95** due to band boundary).

## Salary structure and components created by setup

`setup_central_african_republic()` (`setup.py:2929-2931`) only calls `_create_central_african_republic_settings()` (`setup.py:2934-2954`). That function seeds all values above when `pit_bands` is empty, including `cnss_ceiling = 600000`. It creates no components, Income Tax Slab or salary structure.

The components the calculator writes to already exist on this site, created by other countries' setup:

- **CNSS Employee**: Deduction, abbr CNSSe, exempt from income tax.
- **CNSS Employer**: Employer Contribution, abbr CNSSr.
- **PIT**: Deduction.

Build a CAR salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [CAR CNSS Remittance](../reports/car-cnss-remittance.md)
- [CAR PIT Return](../reports/car-pit-return.md)

## Edge cases and known limitations

1. **`pit_threshold` is not read.** Setting `pit_threshold` has no effect; PIT is zero when annual taxable ≤ 600,000 (hardcoded in `_compute_pit`).

> **Unverified:** ACFPE professional training contribution (employer 2%) and CDS social dialogue contribution (employer 10%) have been cited by a single source. These are not modelled. An administrator should verify the current statutory basis before applying them.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
