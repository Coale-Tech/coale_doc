---
title: Libya
order: 290
---

Libya uses the Libyan Dinar (LYD). The calculator covers five statutory deductions: Social Security Fund (SSF) employee and employer contributions, the Solidarity Fund levy, PIT progressive income tax, and the Jehad Tax. Rates are sourced from PwC Worldwide Tax Summaries (2026 edition). The tax year runs 1 January to 31 December.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| SSF Employee | Employee | Gross pay | 5.125 % (no cap) — see edge case | `ssf_employee_rate` |
| SSF Employer | Employer | Gross pay | 14.35 % (no cap) — see edge case | `ssf_employer_rate` |
| Solidarity Fund | Employee | Gross pay | 1 % (hardcoded) | — (not read from settings) |
| PIT | Employee | Annual taxable (gross − SSF emp − Solidarity) | 5 % on first LYD 12,000/year; 10 % above | `pit_bands` |
| Jehad Tax | Employee | Gross pay | Tiered: < LYD 50 → 1 %; LYD 50–100 → 2 %; > LYD 100 → 3 % (hardcoded) | — (not read from settings) |

## Settings

**Libya Payroll Settings** is a singleton DocType. Navigate to `/desk/libya-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Libya deductions are active |
| SSF Employee Rate | `ssf_employee_rate` | Percent | 3.75 | Employee SSF rate — **see edge case** |
| SSF Employer Rate | `ssf_employer_rate` | Percent | 11.25 | Employer SSF rate — **see edge case** |
| SSF Ceiling (LYD) | `ssf_ceiling` | Currency | 0 | Monthly gross cap for SSF (0 = uncapped) |
| Jehad Tax Rate | `jehad_tax_rate` | Percent | 4 | Field exists but is **not read** by the calculator |
| Solidarity Fund Rate | `solidarity_fund_rate` | Percent | 3 | Field exists but is **not read** by the calculator |
| Tax-Free Threshold (LYD) | `tax_free_threshold` | Currency | 0 | Annual PIT-free threshold |
| Libya Tax Bands | `pit_bands` | Table → Libya PIT Band | (see below) | Progressive PIT brackets (annual LYD) |

### PIT Bands child table — seeded rows

| From (LYD/year) | To (LYD/year) | Rate % |
|---|---|---|
| 0 | 12,000 | 5 |
| 12,001 | 0 (unbounded) | 10 |

## How PIT is computed

`calculators/libya.py:_compute_pit()`:

1. **Taxable income** — `max(gross − ssf_emp − solidarity, 0)` (solidarity is hardcoded 1 %).
2. **Annualise** — `taxable × 12`.
3. **Apply PIT**: if annual ≤ 12,000 → `annual × 5 %`; otherwise `12,000 × 5 % + (annual − 12,000) × 10 %`.
4. Return `tax_annual ÷ 12`.

**Jehad Tax** (`_compute_jehad`): tiered on **monthly gross** — < LYD 50 → 1 %; LYD 50–100 → 2 %; > LYD 100 → 3 %. For any realistic monthly salary (> LYD 100), the effective rate is 3 % of gross.

## Worked examples

Settings as seeded by `setup.py`: `ssf_employee_rate = 5.125 %`, `ssf_employer_rate = 14.35 %`, solidarity hardcoded 1 %, PIT bands as above. No salary slips exist; figures from manual calculation.

### Example 1 — LYD 1,000 gross

| Component | Calculation | Amount (LYD/month) |
|---|---|---|
| SSF Employee | 1,000 × 5.125 % | 51.25 |
| SSF Employer | 1,000 × 14.35 % | 143.50 |
| Solidarity Fund | 1,000 × 1 % | 10.00 |
| taxable | 1,000 − 51.25 − 10 | 938.75 |
| PIT annual | 938.75 × 12 = 11,265 ≤ 12,000 → 11,265 × 5 % = 563.25 ÷ 12 | **46.94** |
| Jehad Tax | 1,000 > 100 → 1,000 × 3 % | **30.00** |

### Example 2 — LYD 3,000 gross

| Component | Calculation | Amount (LYD/month) |
|---|---|---|
| SSF Employee | 3,000 × 5.125 % | 153.75 |
| SSF Employer | 3,000 × 14.35 % | 430.50 |
| Solidarity Fund | 3,000 × 1 % | 30.00 |
| taxable | 2,816.25 |
| PIT annual | 2,816.25 × 12 = 33,795; PIT = 12,000 × 5 % + (33,795 − 12,000) × 10 % = 600 + 2,179.5 = 2,779.5 ÷ 12 | **231.63** |
| Jehad Tax | 3,000 × 3 % | **90.00** |

### Example 3 — LYD 6,000 gross

| Component | Calculation | Amount (LYD/month) |
|---|---|---|
| SSF Employee | 6,000 × 5.125 % | 307.50 |
| SSF Employer | 6,000 × 14.35 % | 861.00 |
| Solidarity Fund | 6,000 × 1 % | 60.00 |
| taxable | 5,632.50 |
| PIT annual | 67,590; PIT = 600 + (67,590 − 12,000) × 10 % = 600 + 5,559 = 6,159 ÷ 12 | **513.25** |
| Jehad Tax | 6,000 × 3 % | **180.00** |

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
| Jehad Tax | JHD | Deduction | No | No |

## Reports

- [Libya PIT Return](../reports/libya-pit-return.md)
- [Libya SSF Remittance](../reports/libya-ssf-remittance.md)

## Edge cases and known limitations

1. **SSF rate mismatch: DocType defaults vs. seeded values** — `libya_payroll_settings.json` defaults are **3.75 % employee / 11.25 % employer** (Law 13/1980 original statutory rates), but `setup.py:3149–3150` seeds the live record at **5.125 % / 14.35 %** (PwC 2026 updated rates). The calculator fallbacks at `calculators/libya.py:28,34` also use 5.125 % / 14.35 %. A DocType-default-only install will apply the old Law 13/1980 rates.

2. **`jehad_tax_rate` and `solidarity_fund_rate` fields are unused** — The DocType has `jehad_tax_rate` (default 4 %) and `solidarity_fund_rate` (default 3 %), but `calculators/libya.py` uses **hardcoded** values: solidarity is always `gross × 0.01` (line 40), and Jehad Tax uses a hardcoded tiered function (lines 71–79). Changing these DocType fields has no effect on calculations.

3. **Jehad Tax at realistic salaries is always 3 %** — The tiered thresholds (LYD 50, LYD 100) are trivially small; any monthly salary above LYD 100 (i.e., virtually all formal-sector salaries) falls in the 3 % band.

4. **No Libya employees on site** — No salary slips exist. All figures are from manual calculation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
