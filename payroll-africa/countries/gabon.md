---
title: Gabon
order: 200
---

Gabon is supported by `GabonCalculator` (`calculators/gabon.py`) and paid in Central African CFA francs (XAF). The calculator is written to compute CNSS employee and employer contributions on pay capped at 1,500,000 per month, with a switch for the 2026 CNSS reform rates, and progressive IRGP/PIT on annualised pay after the employee's CNSS.

Setup seeds **Gabon Payroll Settings** only. The site has no Gabon company or employees, so the examples come from the calculator API.

The registry key is `Gabon` (`engine/registry.py:36`); the enable flag is `enable_gabon` (`boot.py:39`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | min(gross, ceiling) | Reform on: `cnss_employee_rate` or 5%; reform off: or 2.5%. Ceiling 1,500,000 | `use_2026_reform`, `cnss_employee_rate`, `cnss_ceiling` |
| CNSS Employer | Employer | min(gross, ceiling) | Reform on: `cnss_employer_rate` or 18%; reform off: or 16.5% | `cnss_employer_rate`, `cnss_ceiling` |
| PIT (IRGP) | Employee | (gross − CNSS Employee) × 12 | `pit_bands` table rows (0%–35%); hardcoded brackets as fallback. Zero if annual taxable ≤ `pit_threshold_annual` | `pit_threshold_annual`, `pit_bands` |

The `X or Y` defaults apply only when the settings value is 0 or empty.

## Settings

**Gabon Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/gabon-payroll-settings`.

![Gabon Payroll Settings form](../images/gabon-01-settings.png)

The form's Currency fields show the site default currency symbol (`Sh`). The values are XAF.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | Not read by any code. The real switch is **Payroll Africa Settings > Enable Gabon** (`enable_gabon`). |
| **CNSS** section | | | | | |
| Use 2026 Reform Rates | `use_2026_reform` | Check | 1 | 1 | Selects which fallback rates apply when the rate fields are empty. |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 2.5 | 5 | — |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 20.1 | 18 | — |
| CNSS Ceiling (XAF) | `cnss_ceiling` | Currency | 1500000 | 1,500,000 | — |
| **PIT** section | | | | | |
| PIT Annual Threshold (XAF) | `pit_threshold_annual` | Currency | 2160000 | 2,160,000 | — |
| **Gabon Tax Bands** section | | | | | |
| Gabon Tax Bands | `pit_bands` | Table (Gabon PIT Band) | — | 7 rows | Read when populated; see the seeded rows below. |

**Gabon PIT Band** columns: **From Amount** (`from_amount`), **To Amount** (`to_amount`), **Rate (%)** (`rate`), all required. Seeded rows (`setup.py:3000-3008`), same as live:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 1,500,000 | 0 |
| 1,500,001 | 1,920,000 | 5 |
| 1,920,001 | 2,700,000 | 10 |
| 2,700,001 | 3,600,000 | 15 |
| 3,600,001 | 5,160,000 | 20 |
| 5,160,001 | 7,500,000 | 25 |
| 7,500,001 | 0 (no limit) | 35 |

The calculator reads these rows when the table is populated (see How income tax is computed).

## How income tax is computed

`compute()` (`calculators/gabon.py:31-75`):

1. Line 36 reads `use_2026_reform` (live: 1). With reform on, the employee rate is `cnss_employee_rate` or 5% and the employer rate is `cnss_employer_rate` or 18%; with reform off, the fallbacks are 2.5% and 16.5%.
2. CNSS base = min(gross, `cnss_ceiling` or 1,500,000). Employee and employer contributions = base × rate.
3. Taxable = max(gross − CNSS Employee, 0).

`_compute_pit(taxable)` (`gabon.py:77-118`):

1. Annual = taxable × 12. If annual ≤ `pit_threshold_annual` (live 2,160,000), PIT = 0.
2. The `pit_bands` table is read when it contains rows (live: seven seeded rows). The bands are applied cumulatively to the annual income from zero (see the table in Settings). When the table is empty, the hardcoded fallback brackets apply: 2,160,000–3,000,000 at 5%; 3,000,000–4,800,000 at 10%; 4,800,000–7,200,000 at 15%; 7,200,000–9,600,000 at 20%; 9,600,000–12,000,000 at 25%; 12,000,000–24,000,000 at 30%; above 24,000,000 at 35%.
3. Monthly PIT = annual tax / 12; the PIT row is emitted only if > 0.

## Worked examples

These figures come from `payroll_africa.api.calculate_deductions(country="Gabon", gross_pay=…)` on the site. Live settings: reform on, employee 5%, employer 18%, ceiling 1,500,000, annual threshold 2,160,000, seven `pit_bands` rows seeded.

| Gross (XAF) | CNSS Employee | CNSS Employer | PIT | Employee total | Net pay | Cost to company |
|---|---|---|---|---|---|---|
| 200,000 | 10,000 | 36,000 | 4,749.99 | 14,749.99 | 185,250.01 | 236,000 |
| 500,000 | 25,000 | 90,000 | 56,749.94 | 81,749.94 | 418,250.06 | 590,000 |
| 1,500,000 | 75,000 | 270,000 | 374,249.91 | 449,249.91 | 1,050,750.09 | 1,770,000 |
| 2,000,000 | 75,000 (capped) | 270,000 (capped) | 549,249.91 | 624,249.91 | 1,375,750.09 | 2,270,000 |

PIT at 500,000 is computed as follows. CNSS Employee is 25,000, so taxable is 475,000 and annual is 5,700,000. The seven seeded `pit_bands` give:

| Band (XAF/year) | Amount in band | Rate | Tax |
|---|---|---|---|
| 0 – 1,500,000 | 1,500,000 | 0% | 0 |
| 1,500,001 – 1,920,000 | 419,999 | 5% | 20,999.95 |
| 1,920,001 – 2,700,000 | 780,000 | 10% | 78,000 |
| 2,700,001 – 3,600,000 | 900,000 | 15% | 135,000 |
| 3,600,001 – 5,160,000 | 1,560,000 | 20% | 312,000 |
| 5,160,001 – 5,700,000 | 539,999 | 25% | 134,999.75 |
| **Total annual** | | | **680,999.70** |
| **Monthly PIT** | | | **56,749.98** (live: **56,749.94**) |

The small difference comes from the 1-XAF gap at each band boundary (`from_amount` 1,500,001 rather than 1,500,000).

## Salary structure and components created by setup

`setup_gabon()` (`setup.py:2985-2987`) only calls `_create_gabon_settings()` (`setup.py:2990-3012`). That seeds the settings above when `pit_bands` is empty, including `effective_from` 2026-01-01 and rates 5 / 18. It creates no components, Income Tax Slab or salary structure.

The components the calculator writes to exist on this site because other countries' setup created them:

- **CNSS Employee**: Deduction, abbr CNSSe, exempt from income tax.
- **CNSS Employer**: Employer Contribution, abbr CNSSr.
- **PIT**: Deduction, `variable_based_on_taxable_salary` 1.

Create a Gabon salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Gabon CNSS Remittance](../reports/gabon-cnss-remittance.md)
- [Gabon IRGP Return](../reports/gabon-irgp-return.md)

## Edge cases and known limitations

1. **DocType defaults disagree with code and setup.** The JSON defaults are employee 2.5% and employer 20.1%. Setup seeds 5 / 18, and the code falls back to 5 / 18 with reform on, or 2.5 / 16.5 with it off. A fresh settings record created from JSON defaults, without setup, would charge 2.5% / 20.1%.
2. **Module docstring describes other rates** (`gabon.py:1-22`): pension 5% / 11%, family 5%, work injury 2%, CNAMGS 4.1%. Only CNSS employee and employer are implemented.
3. **Hardcoded fallback brackets start at 2,160,000.** When `pit_bands` is empty, PIT uses the hardcoded brackets that begin at 2,160,000 regardless of `pit_threshold_annual`. Because the live `pit_bands` table is populated, this does not affect normal operation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Congo](congo.md)
- [Countries](README.md)
