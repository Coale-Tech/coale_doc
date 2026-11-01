---
title: Seychelles
order: 430
---

Seychelles uses the Seychellois Rupee (SCR). The calculator covers two statutory items: a Social Security employer levy (SSCR — Seychelles Social Security Commission) and PAYE progressive income tax. There is no employee social-security contribution in the current implementation. Rates follow the Seychelles Revenue Commission (SRC) 2026 schedule.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| Social Security Employer | Employer | Gross pay capped at SCR 15,000/month | 5 % on capped base | `social_security_rate`, `social_security_ceiling` |
| PAYE | Employee | Monthly gross (progressive bands) | 0–30 % (4 monthly bands) | `paye_bands` (monthly SCR); `tax_free_threshold` |

## Settings

**Seychelles Payroll Settings** is a singleton DocType. Navigate to `/desk/seychelles-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date; `setup.py` sets this to 2026-01-01 |
| Enabled | `enabled` | Check | 1 | Whether Seychelles deductions are active |
| Tax-Free Threshold (SCR) | `tax_free_threshold` | Currency | 8,555.50 | Monthly PAYE tax-free threshold (SCR). Used by the calculator as the zero-rate floor when `paye_bands` is empty. |
| Social Security Employer Rate | `social_security_rate` | Percent | 5 | Employer SSCR levy rate |
| Social Security Monthly Ceiling (SCR) | `social_security_ceiling` | Currency | 15,000 | Monthly gross cap for Social Security employer levy |
| Seychelles Tax Bands | `paye_bands` | Table → Seychelles PAYE Band | (see below) | Monthly PAYE bands (SCR) |

### PAYE Bands child table — seeded rows

Note: these are **monthly** gross income bands (unique among the payroll_africa countries, which mostly use annual bands).

| From (SCR/month) | To (SCR/month) | Rate % |
|---|---|---|
| 0 | 8,555.50 | 0 |
| 8,555.50 | 10,000 | 15 |
| 10,000 | 83,333 | 20 |
| 83,333 | 0 (unbounded) | 30 |

## How PAYE is computed

`calculators/seychelles.py:_compute_paye()` operates on **monthly** gross directly (not annualised):

1. If `paye_bands` table is populated, iterates the table's monthly SCR bands and applies the marginal rate on each slice of gross.
2. Otherwise reads `tax_free_threshold` from settings (default SCR 8,555.50/month) as the zero-rate floor, then applies hardcoded monthly brackets.
3. Returns the monthly PAYE amount (no division by 12).

This is the only country in the app whose PAYE uses monthly bands directly. The Income Tax Slab **Seychelles PAYE 2026** (SCR) is created by `setup.py` with the equivalent annual thresholds (monthly × 12).

## Worked examples

Default settings: `social_security_rate = 5 %`, `social_security_ceiling = 15,000`, PAYE bands as above. No salary slips exist; figures from manual calculation.

### Example 1 — SCR 8,000 gross (below tax-free threshold)

| Component | Calculation | Amount (SCR/month) |
|---|---|---|
| Social Security Employer | min(8,000, 15,000) × 5 % | **400.00** |
| PAYE | 8,000 ≤ 8,555.50 → 0 | **0.00** |

### Example 2 — SCR 12,000 gross

| Component | Calculation | Amount (SCR/month) |
|---|---|---|
| Social Security Employer | min(12,000, 15,000) × 5 % | **600.00** |
| PAYE | (10,000 − 8,555.50) × 15 % = 1,444.50 × 15 % = 216.68; (12,000 − 10,000) × 20 % = 2,000 × 20 % = 400.00; total | **616.68** |

### Example 3 — SCR 100,000 gross (crosses all three active bands)

| Component | Calculation | Amount (SCR/month) |
|---|---|---|
| Social Security Employer | min(100,000, 15,000) × 5 % | **750.00** |
| PAYE | (10,000 − 8,555.50) × 15 % = 216.68; (83,333 − 10,000) × 20 % = 73,333 × 20 % = 14,666.60; (100,000 − 83,333) × 30 % = 16,667 × 30 % = 5,000.10; total | **19,883.38** |

## Salary structure and components created by setup

`setup.py:setup_seychelles()` creates (all inline, no separate helper functions):

- **Salary structure**: "Seychelles Payroll Template" (currency SCR).
- **Income Tax Slab**: "Seychelles PAYE 2026" (SCR).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| PAYE | PAYE | Deduction | No | Yes |
| Social Security Employer | SSr | Employer Contribution | No | No |

## Reports

- [Seychelles PAYE Return](../reports/seychelles-paye-return.md)

## Edge cases and known limitations

1. **Monthly bands (not annual)** — Seychelles is unique in the app in using monthly gross bands. The `paye_bands` table rows represent monthly SCR thresholds. The calculator applies them to monthly gross directly without multiplying by 12. If you update the bands, enter monthly amounts (not annual).

2. **DocType `effective_from` default vs. setup value** — The DocType JSON default is `2025-01-01` but `setup.py:4158` sets `effective_from = "2026-01-01"`. A seeded record will show 2026.

3. **No employee social-security contribution** — There is no employee-side social security deduction. The SSCR levy falls entirely on the employer.

4. **No Seychelles employees on site** — No salary slips exist. All figures are from manual calculation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
