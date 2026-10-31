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
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 3 | Employee CNSS rate — **see edge case** |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 9 | Employer CNSS rate — **see edge case** |
| CNSS Ceiling (KMF) | `cnss_ceiling` | Currency | 0 | Static ceiling override (0 = use minimum-wage multiplier) |
| Monthly Minimum Wage (KMF) | `minimum_wage` | Currency | 55,000 | Minimum wage used to compute the CNSS ceiling (8× minimum_wage) |
| Tax-Free Threshold (KMF) | `pit_threshold` | Currency | 0 | Annual PIT-free threshold (stored; not used by calculator directly) |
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
5. If annual ≤ 360,000 → PIT = 0; otherwise iterate `pit_bands`-equivalent hardcoded brackets.
6. Return `tax_annual ÷ 12`.

Note: the calculator uses its own hardcoded brackets list (identical to the seeded bands), not the `pit_bands` table from settings.

## Worked examples

Settings as seeded by `setup.py`: `cnss_employee_rate = 3.5 %` (see edge case), `cnss_employer_rate = 10.5 %`, `minimum_wage = 55,000`, CNSS ceiling = 55,000 × 8 = 440,000 KMF. No salary slips exist; figures from manual calculation.

> **Note:** All examples use the rates set by `setup.py` (3.5 % / 10.5 %), not the DocType JSON defaults (3 % / 9 %). The calculator uses `settings.minimum_wage or 75,000` as fallback, so if the settings doc is blank the ceiling would be 75,000 × 8 = 600,000 instead.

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

1. **CNSS rates: DocType defaults vs. seeded values** — `comoros_payroll_settings.json` defaults are **3 % employee / 9 % employer**, but `setup.py:3447–3448` seeds the live record at **3.5 % / 10.5 %**. The calculator fallbacks at `calculators/comoros.py:19–20` also use 3.5 % / 10.5 %. A DocType-default-only install will use the lower rates.

2. **Calculator `minimum_wage` fallback is 75,000, not 55,000** — `calculators/comoros.py:15` uses `flt(self.settings.minimum_wage or 75000)`, but the DocType default and `setup.py` both use **55,000**. If the settings record is missing entirely, the ceiling would be 600,000 instead of 440,000. In practice the record always exists as a singleton.

3. **All Comoros rates are unverified estimates** — `setup.py:3432` docstring: `"CNSS split CONFIRM-NEEDED"`. `_create_comoros_income_tax_slab()` comment: `"estimated bands — CONFIRM-NEEDED"`. Do not use these rates for compliance without verifying against official CNSS Comoros and DGI Comoros publications.

4. **PIT calculator ignores `pit_bands` table** — The `_compute_pit()` function uses its own hardcoded bracket list identical to the seeded bands; changing `pit_bands` rows in the UI has no effect.

5. **No Comoros employees on site** — No salary slips exist. All figures are from manual calculation against estimated rates.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
