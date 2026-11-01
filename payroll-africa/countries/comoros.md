---
title: Comoros
order: 110
---

Comoros uses the Comorian Franc (KMF). The calculator covers CNSS (Caisse Nationale de Sécurité Sociale) employee and employer contributions and PIT (progressive income tax). The formal employment sector is small and published statutory data is limited; the rates in this implementation are estimates that require confirmation against official CNSS and DGI Comoros sources. The setup.py comment explicitly marks rates as `CONFIRM-NEEDED`.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | Gross pay capped at 8× minimum wage | 3.5 % | `cnss_employee_rate`, `minimum_wage` (ceiling = min_wage × 8) |
| CNSS Employer | Employer | Gross pay capped at 8× minimum wage | 10.5 % | `cnss_employer_rate`, `minimum_wage` |
| PIT | Employee | Annual taxable (gross minus CNSS employee) | Progressive 0–30 % (5 brackets) | `pit_bands` (annual KMF) |

## Settings

**Comoros Payroll Settings** is a singleton DocType. Navigate to `/desk/comoros-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Comoros deductions are active |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 3.5 | Employee CNSS rate. **Unverified** — confirm against official CNSS Comoros. |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 10.5 | Employer CNSS rate. **Unverified** — confirm against official CNSS Comoros. |
| CNSS Ceiling (KMF) | `cnss_ceiling` | Currency | 0 | Static ceiling override (0 = use minimum-wage multiplier) |
| Monthly Minimum Wage (KMF) | `minimum_wage` | Currency | 55,000 | Minimum wage used to compute the CNSS ceiling (8× minimum_wage) |
| Tax-Free Threshold (KMF) | `pit_threshold` | Currency | 360,000 | Annual PIT-free threshold; used by calculator in the hardcoded-fallback path when `pit_bands` is empty. **Unverified** — confirm against DGI Comoros. |
| Comoros Tax Bands | `pit_bands` | Table → Comoros PIT Band | (see below) | Progressive PIT brackets (annual KMF) |

### PIT Bands child table — seeded rows

> **Unverified:** These bands are flagged as estimates in `setup.py:_create_comoros_settings()`. They should be confirmed against official DGI Comoros publications before live use.

| From (KMF/year) | To (KMF/year) | Rate % |
|---|---|---|
| 0 | 360,000 | 0 |
| 360,001 | 720,000 | 10 |
| 720,001 | 1,440,000 | 15 |
| 1,440,001 | 2,880,000 | 20 |
| 2,880,001 | 0 (unbounded) | 30 |

## How PIT is computed

`calculators/comoros.py:_compute_pit()`:

1. **CNSS ceiling** — `ceiling = minimum_wage × 8`; CNSS base = `min(gross, ceiling)`.
2. **CNSS employee** — `base × cnss_employee_rate`.
3. **Taxable income** — `max(gross − cnss_emp, 0)`.
4. **Annualise** — `taxable × 12`.
5. **Apply brackets** — reads from `pit_bands` table if populated; otherwise if annual ≤ `pit_threshold` (default 360,000 KMF) → PIT = 0, then applies hardcoded brackets equivalent to the seeded bands.
6. Return `tax_annual ÷ 12`.

## Worked examples

> **Unverified:** These examples use the estimated rates (3.5 % / 10.5 %) flagged in `setup.py`. Do not rely on them for compliance without verifying against official CNSS and DGI Comoros publications.

Settings: `cnss_employee_rate = 3.5 %`, `cnss_employer_rate = 10.5 %`, `minimum_wage = 55,000`, CNSS ceiling = 55,000 × 8 = 440,000 KMF. No salary slips exist; figures from manual calculation.

### Example 1 — KMF 60,000 gross

| Component | Calculation | Amount (KMF/month) |
|---|---|---|
| CNSS Employee | min(60,000, 440,000) × 3.5 % | 2,100.00 |
| CNSS Employer | min(60,000, 440,000) × 10.5 % | 6,300.00 |
| taxable | 60,000 − 2,100 | 57,900 |
| annual taxable | 57,900 × 12 | 694,800 |
| PIT: 0–360k=0, 360–694.8k×10% = 33,480 ÷ 12 | | **2,790.00** |

### Example 2 — KMF 150,000 gross

| Component | Calculation | Amount (KMF/month) |
|---|---|---|
| CNSS Employee | min(150,000, 440,000) × 3.5 % | 5,250.00 |
| CNSS Employer | min(150,000, 440,000) × 10.5 % | 15,750.00 |
| taxable | 144,750 |
| annual taxable | 1,737,000 |
| PIT: 0–360k=0, 360–720k×10%=36,000, 720–1440k×15%=108,000, 1440–1737k×20%=59,400 = 203,400 ÷ 12 | | **16,950.00** |

### Example 3 — KMF 400,000 gross (above ceiling)

| Component | Calculation | Amount (KMF/month) |
|---|---|---|
| CNSS Employee | min(400,000, 440,000) × 3.5 % = 400,000 × 3.5 % | 14,000.00 |
| CNSS Employer | 400,000 × 10.5 % | 42,000.00 |
| taxable | 386,000 |
| annual taxable | 4,632,000 |
| PIT: 0–360k=0, 360–720k×10%=36,000, 720–1440k×15%=108,000, 1440–2880k×20%=288,000, 2880–4632k×30%=525,600 = 957,600 ÷ 12 | | **79,800.00** |

## Salary structure and components created by setup

`setup.py:setup_comoros()` creates:

- **Salary structure**: "Comoros Payroll Template" (currency KMF).
- **Income Tax Slab**: "Comoros PIT 2026" (KMF).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| PIT | PIT | Deduction | No | Yes |
| CNSS Employee | CNSSe | Deduction | Yes | No |
| CNSS Employer | CNSSr | Employer Contribution | No | No |

## Reports

- [Comoros CNSS Remittance](../reports/comoros-cnss-remittance.md)
- [Comoros PIT Return](../reports/comoros-pit-return.md)

## Edge cases and known limitations

1. **All Comoros rates are unverified estimates** — `setup.py:3432` docstring: `"CNSS split CONFIRM-NEEDED"`. `_create_comoros_income_tax_slab()` comment: `"estimated bands — CONFIRM-NEEDED"`. Do not use these rates for compliance without verifying against official CNSS Comoros and DGI Comoros publications.

2. **No Comoros employees on site** — No salary slips exist. All figures are from manual calculation against estimated rates.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
