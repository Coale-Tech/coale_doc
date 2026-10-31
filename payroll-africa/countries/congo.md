---
title: Congo
order: 120
---

Congo here means the **Republic of the Congo (Congo-Brazzaville)**. It is supported by `CongoCalculator` (`calculators/congo.py`) and paid in Central African CFA francs (XAF). The calculator computes:

- CNSS employer and employee contributions, capped at the CNSS ceiling.
- An employer CAMU health contribution on pay above 500,000.
- Progressive PIT on annualised **gross** pay.

Setup seeds **Congo Payroll Settings** only. The site has no Congo company or employees, so the examples come from the calculator API.

The registry key is `Congo` (`engine/registry.py:37`) and the enable flag is `enable_congo` (`boot.py:40`). Do not confuse it with the Democratic Republic of the Congo. That country's registry key is `Congo, The Democratic Republic of the`, and it has its own calculator, settings (**DRC Payroll Settings**), currency (CDF) and page: [DR Congo](drc.md). An employee whose `payroll_country`, or whose company's country, is `Congo` gets this Brazzaville calculator.

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNSS Employer | Employer | min(gross, `cnss_ceiling` or 1,200,000) | `cnss_rate` or 20.285% | `cnss_rate`, `cnss_ceiling` |
| CNSS Employee | Employee | min(gross, `cnss_ceiling` or **1,500,000**) | `cnss_employee_rate` or 4% | `cnss_employee_rate`, `cnss_ceiling` |
| CAMU Health Employer | Employer | max(gross − 500,000, 0) | `cnamgs_rate` or 0.5% | `cnamgs_rate` |
| PIT | Employee | gross × 12 (CNSS **not** deducted) | Hardcoded annual brackets 5% – 35% above 900,000 | None |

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
| CNSS Employer Rate | `cnss_rate` | Percent | 21.5 | 20.285 | — |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 4 | 4 | Employee CNSS contribution rate (%) |
| CNSS Ceiling (XAF) | `cnss_ceiling` | Currency | 1000000 | 1,200,000 | — |
| CNAMGS Health Employer Rate | `cnamgs_rate` | Percent | 4 | 0.5 | Drives the **CAMU Health Employer** row. |
| **PIT** section | | | | | |
| Tax-Free Threshold (XAF) | `tax_free_threshold` | Currency | 0 | 0 | Not read by the calculator. |
| **Congo Tax Bands** section | | | | | |
| Congo Tax Bands | `pit_bands` | Table (Congo PIT Band) | — | 4 rows | Not read by the calculator. |

The **Congo PIT Band** table has three required columns: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:2973-2978`) match the live site:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 464,000 | 1 |
| 464,001 | 1,000,000 | 10 |
| 1,000,001 | 3,000,000 | 25 |
| 3,000,001 | 0 (no limit) | 40 |

## How income tax is computed

`compute()` (`calculators/congo.py:19-57`) works in four steps:

1. **CNSS Employer** is min(gross, ceiling) × `cnss_rate`/100 (lines 24-31). The ceiling falls back to 1,200,000.
2. **CNSS Employee** is calculated in `_compute_cnss_employee` (lines 59-64) on the same `cnss_ceiling` field, but its fallback is 1,500,000.
3. **CAMU Health Employer** is (gross − 500,000) × `cnamgs_rate`/100 (lines 41-47). The 500,000 threshold is hardcoded.
4. **PIT**: `_compute_pit(gross)` (lines 66-101) takes the **gross** pay, not gross less CNSS:
   1. Annual = gross × 12. If annual ≤ 900,000, PIT is 0.
   2. The hardcoded annual brackets are: 900,000–2,400,000 at 5%; 2,400,000–6,000,000 at 10%; 6,000,000–12,000,000 at 15%; 12,000,000–24,000,000 at 25%; above 24,000,000 at 35%.
   3. Monthly PIT = annual tax / 12.

The **Congo Tax Bands** table (1% / 10% / 25% / 40%) and `tax_free_threshold` play no part in this calculation.

## Worked examples

These figures come from `payroll_africa.api.calculate_deductions(country="Congo", gross_pay=…)` on the site. Live settings: employer 20.285%, employee 4%, ceiling 1,200,000, CAMU 0.5%.

| Gross (XAF) | CNSS Employer | CNSS Employee | CAMU Health Employer | PIT | Employee total | Employer total | Net pay | Cost to company |
|---|---|---|---|---|---|---|---|---|
| 70,000 | 14,199.50 | 2,800 | 0 | none | 2,800 | 14,199.50 | 67,200 | 84,199.50 |
| 200,000 | 40,570 | 8,000 | 0 | 6,250 | 14,250 | 40,570 | 185,750 | 240,570 |
| 500,000 | 101,425 | 20,000 | 0 | 36,250 | 56,250 | 101,425 | 443,750 | 601,425 |
| 1,500,000 | 243,420 (capped at 1,200,000) | 48,000 (capped) | 5,000 | 236,250 | 284,250 | 248,420 | 1,215,750 | 1,748,420 |

Worked PIT at 500,000:

1. Annual gross = 6,000,000.
2. Tax = (2,400,000 − 900,000) × 5% + (6,000,000 − 2,400,000) × 10% = 75,000 + 360,000 = 435,000.
3. Monthly PIT = 435,000 / 12 = **36,250**.

## Salary structure and components created by setup

`setup_congo()` (`setup.py:2957-2959`) only calls `_create_congo_settings()` (`setup.py:2962-2982`). That function seeds the values shown above, but only while `pit_bands` is empty. It creates no components, no Income Tax Slab and no salary structure.

On this site, **CNSS Employee**, **CNSS Employer** and **PIT** exist because other countries' setup created them. **CAMU Health Employer** does **not** exist. Create it as an Employer Contribution before running Congo payroll; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Congo CNSS Remittance](../reports/congo-cnss-remittance.md)
- [Congo PIT Return](../reports/congo-pit-return.md)

## Edge cases and known limitations

1. **PIT ignores CNSS.** `congo.py:50` passes `gross` to `_compute_pit`. Every other CEMAC calculator in this group taxes gross less the employee contribution, and the employee CNSS row exists here. Expected: PIT on gross − CNSS Employee. Actual: PIT on gross.
2. **`pit_bands` and `tax_free_threshold` are ignored.** The seeded table (1% from 0) and the hardcoded brackets (0% to 900,000 a year) give different results, and editing the table changes nothing.
3. **Inconsistent ceiling fallbacks.** The employer fallback is `or 1200000` (`congo.py:25`) and the employee fallback is `or 1500000` (`congo.py:62`). This matters only when `cnss_ceiling` is 0 or empty.
4. **Missing CAMU component.** "CAMU Health Employer" does not exist on the site. The engine logs "Payroll Africa: Missing Salary Component" and drops the row (`engine/salary_slip.py:101-106`).
5. **Naming and docstring drift.** The settings field and label say **CNAMGS** (Gabon's health fund), the emitted row says **CAMU** (Congo's), and the module docstring (`congo.py:1-10`) still describes CNSS at 16%, CNAMGS at 4.1% and "Employee contribution: Typically minimal or 0%". The DocType JSON defaults (21.5%, 1,000,000, 4%) also differ from setup and code (20.285%, 1,200,000, 0.5%).
6. **Rows emitted at 0.** CAMU is always emitted, even as 0, so slips under 500,000 carry a zero CAMU row once the component exists.

## Related pages

- [DR Congo](drc.md)
- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
