---
title: Libya
order: 290
---

Libya uses the Libyan Dinar (LYD). The calculator covers four statutory deductions: Social Security Fund (SSF) employee and employer contributions, the Solidarity Fund levy, and PIT progressive income tax. Rates are sourced from PwC Worldwide Tax Summaries (2026 edition). The tax year runs 1 January to 31 December.

**Note:** The Jehad Tax was abolished effective 14 July 2025 (EY Tax News Update 2025-1651 "Libya cancels Jihad Tax"; confirmed by Orbitax). It has been removed from the calculator. For salary slips dated before 14 July 2025, the tax applied; amounts on submitted historical slips are preserved.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| SSF Employee | Employee | Gross pay | 5.125 % (no cap) | `ssf_employee_rate` |
| SSF Employer | Employer | Gross pay | 14.35 % (no cap) | `ssf_employer_rate` |
| Solidarity Fund | Employee | Gross pay | 1 % | `solidarity_fund_rate` |
| PIT | Employee | Annual taxable (gross − SSF emp − Solidarity) | 5 % on first LYD 12,000/year; 10 % above | `pit_bands` |

## Settings

**Libya Payroll Settings** is a singleton DocType. Navigate to `/desk/libya-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Libya deductions are active |
| SSF Employee Rate | `ssf_employee_rate` | Percent | 5.125 | Employee SSF rate (PwC 2026) |
| SSF Employer Rate | `ssf_employer_rate` | Percent | 14.35 | Employer SSF rate (PwC 2026) |
| SSF Ceiling (LYD) | `ssf_ceiling` | Currency | 0 | Monthly gross cap for SSF (0 = uncapped) |
| Solidarity Fund Rate | `solidarity_fund_rate` | Percent | 1 | Solidarity Fund employee levy rate; read by calculator |
| Tax-Free Threshold (LYD) | `tax_free_threshold` | Currency | 0 | Annual PIT-free threshold |
| Libya Tax Bands | `pit_bands` | Table → Libya PIT Band | (see below) | Progressive PIT brackets (annual LYD) |

### PIT Bands child table — seeded rows

| From (LYD/year) | To (LYD/year) | Rate % |
|---|---|---|
| 0 | 12,000 | 5 |
| 12,001 | 0 (unbounded) | 10 |

## How PIT is computed

`calculators/libya.py:_compute_pit()`:

1. **Taxable income** — `max(gross − ssf_emp − solidarity, 0)`; solidarity reads `solidarity_fund_rate` from settings (default 1 %).
2. **Annualise** — `taxable × 12`.
3. **Apply PIT**: reads from `pit_bands` table if populated; falls back to hardcoded brackets (`12,000 × 5 % + (annual − 12,000) × 10 %`).
4. Return `tax_annual ÷ 12`.

## Worked examples

Settings: `ssf_employee_rate = 5.125 %`, `ssf_employer_rate = 14.35 %`, `solidarity_fund_rate = 1 %`, PIT bands as above. No salary slips exist; figures from manual calculation.

### Example 1 — LYD 1,000 gross

| Component | Calculation | Amount (LYD/month) |
|---|---|---|
| SSF Employee | 1,000 × 5.125 % | 51.25 |
| SSF Employer | 1,000 × 14.35 % | 143.50 |
| Solidarity Fund | 1,000 × 1 % | 10.00 |
| taxable | 1,000 − 51.25 − 10 | 938.75 |
| PIT annual | 938.75 × 12 = 11,265 ≤ 12,000 → 11,265 × 5 % = 563.25 ÷ 12 | **46.94** |

### Example 2 — LYD 3,000 gross

| Component | Calculation | Amount (LYD/month) |
|---|---|---|
| SSF Employee | 3,000 × 5.125 % | 153.75 |
| SSF Employer | 3,000 × 14.35 % | 430.50 |
| Solidarity Fund | 3,000 × 1 % | 30.00 |
| taxable | 2,816.25 |
| PIT annual | 2,816.25 × 12 = 33,795; PIT = 12,000 × 5 % + (33,795 − 12,000) × 10 % = 600 + 2,179.5 = 2,779.5 ÷ 12 | **231.63** |

### Example 3 — LYD 6,000 gross

| Component | Calculation | Amount (LYD/month) |
|---|---|---|
| SSF Employee | 6,000 × 5.125 % | 307.50 |
| SSF Employer | 6,000 × 14.35 % | 861.00 |
| Solidarity Fund | 6,000 × 1 % | 60.00 |
| taxable | 5,632.50 |
| PIT annual | 67,590; PIT = 600 + (67,590 − 12,000) × 10 % = 600 + 5,559 = 6,159 ÷ 12 | **513.25** |

## Salary structure and components created by setup

`setup.py:setup_libya()` creates:

- **Salary structure**: "Libya Payroll Template" (currency LYD).
- **Income Tax Slab**: "Libya PIT 2025" (LYD, same two-band structure).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| PIT | PIT | Deduction | No | Yes |
| SSF Employee | SSFe | Deduction | Yes | No |
| SSF Employer | SSFr | Employer Contribution | No | No |
| Solidarity Fund | SOL | Deduction | No | No |

## Reports

- [Libya PIT Return](../reports/libya-pit-return.md)
- [Libya SSF Remittance](../reports/libya-ssf-remittance.md)

## Edge cases and known limitations

1. **Jehad Tax abolished** — Effective 14 July 2025, the Jehad Tax was cancelled by Libyan authorities (EY Tax News Update 2025-1651; Orbitax). The `_compute_jehad` method and all Jehad Tax results have been removed from the calculator. The `jehad_tax_rate` DocType field has been removed. For salary slips processed before that date, historical computed amounts on submitted slips remain in the database and are not altered.

2. **SSF 5.125 % / 14.35 % and Solidarity 1 % are verified** — PwC Worldwide Tax Summaries Libya (May 2026 edition) confirms these rates. No change required.

3. **No Libya employees on site** — No salary slips exist. All figures are from manual calculation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
