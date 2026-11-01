---
title: Congo
order: 120
---

Congo here means the **Republic of the Congo (Congo-Brazzaville)**. It is supported by `CongoCalculator` (`calculators/congo.py`) and paid in Central African CFA francs (XAF). The calculator computes:

- CNSS employer and employee contributions, capped at the CNSS ceiling.
- An employer CAMU health contribution on pay above 500,000.
- Progressive PIT on annualised pay after the employee CNSS contribution, applied to the `pit_bands` table rows.

Setup seeds **Congo Payroll Settings** and creates four salary components (CNSS Employee, CNSS Employer, CAMU Health Employer and PIT). The site has no Congo company or employees, so the examples come from the calculator API.

The registry key is `Congo` (`engine/registry.py:37`) and the enable flag is `enable_congo` (`boot.py:40`). Do not confuse it with the Democratic Republic of the Congo. That country's registry key is `Congo, The Democratic Republic of the`, and it has its own calculator, settings (**DRC Payroll Settings**), currency (CDF) and page: [DR Congo](drc.md). An employee whose `payroll_country`, or whose company's country, is `Congo` gets this Brazzaville calculator.

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNSS Employer | Employer | min(gross, `cnss_ceiling` or 1,200,000) | `cnss_rate` or 20.285% | `cnss_rate`, `cnss_ceiling` |
| CNSS Employee | Employee | min(gross, `cnss_ceiling` or 1,200,000) | `cnss_employee_rate` or 4% | `cnss_employee_rate`, `cnss_ceiling` |
| CAMU Health Employer | Employer | max(gross − 500,000, 0) | `cnamgs_rate` or 0.5% | `cnamgs_rate` |
| PIT | Employee | (gross − CNSS Employee) × 12 | `pit_bands` rows (1%–40%); hardcoded 5%–35% as fallback above 900,000 | `pit_bands` |

The calculator always emits **CNSS Employee** and **CAMU Health Employer**, even when the amount is 0. PIT is emitted only when it is above 0.

## Settings

**Congo Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/congo-payroll-settings`.

![Congo Payroll Settings form](../images/congo-01-settings.png)

The form's Currency fields show the site default currency symbol (`Sh`). The values are XAF.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | No code reads this field. The effective switch is **Payroll Africa Settings > Enable Congo** (`enable_congo`). |
| **CNSS** section | | | | | |
| CNSS Employer Rate | `cnss_rate` | Percent | 20.285 | 20.285 | — |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 4 | 4 | Employee CNSS contribution rate (%) |
| CNSS Ceiling (XAF) | `cnss_ceiling` | Currency | 1,200,000 | 1,200,000 | — |
| CAMU Solidarity Employer Rate | `cnamgs_rate` | Percent | 0.5 | 0.5 | CAMU solidarity contribution: 0.5% on gross above XAF 500,000. Field name is `cnamgs_rate` for data compatibility. |
| **PIT** section | | | | | |
| Tax-Free Threshold (XAF) | `tax_free_threshold` | Currency | 0 | 0 | Not read by the calculator. |
| **Congo Tax Bands** section | | | | | |
| Congo Tax Bands | `pit_bands` | Table (Congo PIT Band) | — | 4 rows | Read when populated; applied to annual taxable income. |

The **Congo PIT Band** table has three required columns: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:2973-2978`) match the live site:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 464,000 | 1 |
| 464,001 | 1,000,000 | 10 |
| 1,000,001 | 3,000,000 | 25 |
| 3,000,001 | 0 (no limit) | 40 |

## How income tax is computed

`compute()` (`calculators/congo.py:19-57`) works in four steps:

1. **CNSS Employer** is min(gross, `cnss_ceiling` or 1,200,000) × `cnss_rate`/100 (lines 24-31).
2. **CNSS Employee** (`_compute_cnss_employee`, lines 59-64) uses the same `cnss_ceiling` field with the same 1,200,000 fallback.
3. **CAMU Health Employer** is max(gross − 500,000, 0) × `cnamgs_rate`/100 (lines 41-47). The 500,000 threshold is hardcoded.
4. **PIT**: `_compute_pit(taxable)` (lines 66-101) where `taxable` = gross − CNSS Employee:
   1. Annual = taxable × 12. If annual ≤ 900,000, PIT is 0 (hardcoded; not controlled by `tax_free_threshold`).
   2. The `pit_bands` table is read when it contains rows (live: four seeded rows). Bands are applied cumulatively.
   3. Hardcoded fallback: 900,000–2,400,000 at 5%; 2,400,000–6,000,000 at 10%; 6,000,000–12,000,000 at 15%; 12,000,000–24,000,000 at 25%; above 24,000,000 at 35%.
   4. Monthly PIT = annual tax / 12.

The **Congo Tax Bands** table (1% / 10% / 25% / 40%) is applied when populated. `tax_free_threshold` is not read; the 1% first band means PIT is non-zero on all positive income.

## Worked examples

These figures come from `payroll_africa.api.calculate_deductions(country="Congo", gross_pay=…)` on the site. Live settings: employer 20.285%, employee 4%, ceiling 1,200,000, CAMU 0.5%.

| Gross (XAF) | CNSS Employer | CNSS Employee | CAMU Health Employer | PIT | Employee total | Employer total | Net pay | Cost to company |
|---|---|---|---|---|---|---|---|---|
| 70,000 | 14,199.50 | 2,800 | 0 | none | 2,800 | 14,199.50 | 67,200 | 84,199.50 |
| 200,000 | 40,570 | 8,000 | 0 | 32,019.97 | 40,019.97 | 40,570 | 159,980.03 | 240,570 |
| 500,000 | 101,425 | 20,000 | 0 | 138,519.94 | 158,519.94 | 101,425 | 341,480.06 | 601,425 |
| 1,500,000 | 243,420 (capped) | 48,000 (capped) | 5,000 | 527,319.94 | 575,319.94 | 248,420 | 924,680.06 | 1,748,420 |

Worked PIT at 200,000:

1. CNSS Employee = 8,000. Taxable = 192,000; annual = 2,304,000.
2. From `pit_bands`: 464,000 × 1% + (1,000,000 − 464,001) × 10% + (2,304,000 − 1,000,001) × 25% = 4,640 + 53,599.90 + 325,999.75 = **384,239.65** annual. Monthly = **32,019.97**.

## Salary structure and components created by setup

`setup_congo()` (`setup.py:2957-2959`) calls `_create_congo_settings()` (which seeds all values above when `pit_bands` is empty) and `_create_congo_salary_components()` (which upserts CNSS Employee, CNSS Employer, CAMU Health Employer and PIT). It creates no Income Tax Slab or salary structure.

Build a Congo salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Congo CNSS Remittance](../reports/congo-cnss-remittance.md)
- [Congo PIT Return](../reports/congo-pit-return.md)

## Edge cases and known limitations

1. **`tax_free_threshold` is not read.** Setting it has no effect; PIT applies from the first franc because the first `pit_bands` row has rate 1%.
2. **CAMU is always emitted, even as 0.** Slips with gross ≤ 500,000 carry a zero CAMU Health Employer row.
3. **Field name `cnamgs_rate`.** The DocType field is named `cnamgs_rate` (CNAMGS is Gabon's fund) but the label and emitted component are now correctly labelled CAMU. The field name is retained for data compatibility.

> **Unverified:** The 2026 ITS (Impôt sur le Traitement des Salaires) regime and TUS (Taxe Unique sur les Salaires) payroll tax have been reported in some sources. These are not implemented; an administrator using Congo 2026+ should verify whether these contributions apply to their situation.

## Related pages

- [DR Congo](drc.md)
- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
