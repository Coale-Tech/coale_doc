---
title: Sao Tome and Principe
order: 410
---

Sao Tome and Principe is supported by `SaoTomePrincipeCalculator` (`calculators/sao_tome_principe.py`) and paid in dobras (STN). The calculator computes INSS employee and employer contributions on pay capped at the INSS ceiling. It then applies progressive PIT to annualised pay after the employee INSS. Setup seeds **Sao Tome and Principe Payroll Settings** only. The site has no Sao Tome and Principe company or employees, so the examples come from the calculator API.

The registry key is `Sao Tome and Principe` (`engine/registry.py:56`), and the enable flag is `enable_sao_tome` (`boot.py:59`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| INSS Employee | Employee | min(gross, `inss_ceiling` or 500,000) | `inss_employee_rate` or 5% | `inss_employee_rate`, `inss_ceiling` |
| INSS Employer | Employer | min(gross, `inss_ceiling` or 500,000) | `inss_employer_rate` or 7% | `inss_employer_rate`, `inss_ceiling` |
| PIT | Employee | (gross − INSS Employee) × 12 | Hardcoded annual brackets: 10% / 15% / 25% above 600,000 | None |

## Settings

**Sao Tome and Principe Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/sao-tome-and-principe-payroll-settings`.

![Sao Tome and Principe Payroll Settings form](../images/sao-tome-and-principe-01-settings.png)

The form shows Currency fields with the site default currency symbol (`Sh`), but the values are STN.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | No code reads this field. The switch that takes effect is **Payroll Africa Settings > Enable Sao Tome and Principe** (`enable_sao_tome`). |
| **INSS** section | | | | | |
| INSS Employee Rate | `inss_employee_rate` | Percent | 8 | 5 | — |
| INSS Employer Rate | `inss_employer_rate` | Percent | 12 | 7 | — |
| INSS Ceiling (STN) | `inss_ceiling` | Currency | 500000 | 500,000 | — |
| **PIT** section | | | | | |
| Tax-Free Threshold (STN) | `tax_free_threshold` | Currency | 0 | 0 | Not read by the calculator. |
| **Sao Tome and Principe Tax Bands** section | | | | | |
| Sao Tome and Principe Tax Bands | `pit_bands` | Table (Sao Tome PIT Band) | — | 4 rows | Not read by the calculator. |

**Sao Tome PIT Band** has three required columns: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:3059-3064`) match the live site:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 600,000 | 0 |
| 600,001 | 1,200,000 | 10 |
| 1,200,001 | 2,400,000 | 15 |
| 2,400,001 | 0 (no limit) | 25 |

The amounts are annual. The calculator's hardcoded brackets match these rows, but the calculator never reads the table.

## How income tax is computed

`compute()` (`calculators/sao_tome_principe.py:11-26`):

1. Base = min(gross, `inss_ceiling` or 500,000).
2. INSS Employee = base × (`inss_employee_rate` or 5)/100. INSS Employer = base × (`inss_employer_rate` or 7)/100.
3. Taxable = max(gross − INSS Employee, 0).

`_compute_pit(taxable)` (lines 28-38):

1. Annual = taxable × 12. If annual ≤ 600,000, PIT = 0.
2. Hardcoded brackets: 600,000–1,200,000 at 10%; 1,200,000–2,400,000 at 15%; above 2,400,000 at 25%.
3. Monthly PIT = annual tax / 12. The PIT row is emitted only if the result is > 0.

## Worked examples

These figures come from `payroll_africa.api.calculate_deductions(country="Sao Tome and Principe", gross_pay=…)` on the site. Live settings: employee 5%, employer 7%, ceiling 500,000.

| Gross (STN) | INSS Employee | INSS Employer | PIT | Net pay | Cost to company |
|---|---|---|---|---|---|
| 40,000 | 2,000 | 2,800 | none | 38,000 | 42,800 |
| 100,000 | 5,000 | 7,000 | 4,500 | 90,500 | 107,000 |
| 200,000 | 10,000 | 14,000 | 18,500 | 171,500 | 214,000 |
| 600,000 | 25,000 (base capped at 500,000) | 35,000 | 113,750 | 461,250 | 635,000 |

PIT at 200,000 works out as follows:

1. Taxable pay is 190,000, or 2,280,000 a year.
2. Tax = 600,000 × 10% + (2,280,000 − 1,200,000) × 15% = 60,000 + 162,000 = 222,000.
3. Monthly PIT = 222,000 / 12 = **18,500**.

## Salary structure and components created by setup

`setup_sao_tome_and_principe()` (`setup.py:3044-3046`) only calls `_create_sao_tome_and_principe_settings()` (`setup.py:3049-3068`). That function seeds the values above when `pit_bands` is empty; the setup comment says "INSS reform Jan 2025". It creates no components, no Income Tax Slab and no salary structure.

The three components the calculator writes to already exist on this site, created by other countries' setup:

- **INSS Employee**: Deduction, abbr INSSe, exempt from income tax.
- **INSS Employer**: Employer Contribution, abbr INSSr.
- **PIT**: Deduction.

Build the salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Sao Tome INSS Remittance](../reports/sao-tome-inss-remittance.md)
- [Sao Tome PIT Return](../reports/sao-tome-pit-return.md)

## Edge cases and known limitations

1. **The DocType defaults are the old rates.** The JSON defaults are 8% for the employee and 12% for the employer, and the module docstring repeats them (`sao_tome_principe.py:4`, "INSS: Employee 8%, Employer 12%"). Setup seeds 5% and 7% (`setup.py:3056-3057`), and the code falls back to 5% and 7%. A settings record created from JSON defaults without setup would charge 8% and 12%.
2. **`pit_bands` and `tax_free_threshold` are ignored.** The brackets are hardcoded (`sao_tome_principe.py:33-34`), so editing the table has no effect.
3. **Currency label only.** Amounts are entered and computed in STN. The labels say "(STN)", but the form displays the site's default currency symbol.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
