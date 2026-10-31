---
title: Tunisia
order: 510
---

Tunisia uses the Tunisian Dinar (TND). The calculator implements four statutory deductions: CNSS employee and employer contributions, the Social Solidarity Contribution (SSC), and IRPP (Impôt sur le Revenu des Personnes Physiques) progressive income tax. Rates follow the 2025 Finance Law (LF2025, Law 48/2024) effective 1 January 2025.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | Gross pay | 9.68 % of gross (no cap) | `cnss_employee_rate` |
| CNSS Employer | Employer | Gross pay | 17.07 % of gross (standard); 16.57 % for wholly-exporting industrial companies | `cnss_employer_rate`, `cnss_employer_export_rate`; toggled by `is_exporting_company` |
| Social Solidarity Contribution | Employee | Gross pay | 0.5 % of gross (2023–2026) | `ssc_rate` |
| IRPP | Employee | Annual taxable (after CNSS, professional deduction) | Progressive 0–40 % (8 brackets, annual TND) | `irpp_bands`, `professional_deduction_rate`, `professional_deduction_cap` |

## Settings

**Tunisia Payroll Settings** is a singleton DocType. Navigate to `/desk/tunisia-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Tunisia deductions are active |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 9.18 | Employee CNSS rate — **see edge case below** |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 17.07 | Standard employer CNSS rate |
| Is Exporting Company | `is_exporting_company` | Check | 0 | Enables the reduced employer rate for wholly-exporting industrial companies |
| Employer Export Rate | `cnss_employer_export_rate` | Percent | 16.57 | Reduced employer CNSS rate for exporting companies |
| SSC Rate | `ssc_rate` | Percent | 0.5 | Social Solidarity Contribution rate on gross salary |
| Professional Deduction Rate | `professional_deduction_rate` | Percent | 10 | Professional expense deduction rate on gross salary |
| Professional Deduction Cap | `professional_deduction_cap` | Currency | 2,000 | **Annual** cap on professional expense deduction (TND) |
| IRPP Bands | `irpp_bands` | Table → Tunisia PAYE Band | (see below) | Progressive IRPP brackets (annual TND) |

### IRPP Bands child table — seeded rows

| From (TND/year) | To (TND/year) | Rate % |
|---|---|---|
| 0 | 5,000 | 0 |
| 5,001 | 10,000 | 15 |
| 10,001 | 20,000 | 25 |
| 20,001 | 30,000 | 30 |
| 30,001 | 40,000 | 33 |
| 40,001 | 50,000 | 36 |
| 50,001 | 70,000 | 38 |
| 70,001 | 0 (unbounded) | 40 |

## How IRPP is computed

`calculators/tunisia.py:_compute_irpp()` steps:

1. **Deduct CNSS employee** — `net_after_cnss = gross − cnss_emp`.
2. **Professional expense deduction** — `min(net_after_cnss × 10 %, annual_cap ÷ 12)` (monthly cap = 2,000 ÷ 12 ≈ 166.67 TND).
3. **Monthly taxable** — `max(net_after_cnss − prof_deduction, 0)`.
4. **Annual taxable** — `monthly_taxable × 12`.
5. **Apply IRPP brackets** — uses `irpp_bands` table; falls back to `_irpp_hardcoded` if table is empty.
6. Return `tax_annual ÷ 12`.

The Income Tax Slab **Tunisia IRPP 2025** (TND) is created by `setup.py` with identical bands.

## Worked examples

Default settings as seeded: `cnss_employee_rate = 9.68 %`, `ssc_rate = 0.5 %`, `professional_deduction_cap = 2,000 (annual)`. No salary slips exist; figures from manual calculation.

### Example 1 — TND 1,500 gross

| Component | Calculation | Amount (TND/month) |
|---|---|---|
| CNSS Employee | 1,500 × 9.68 % | 145.20 |
| CNSS Employer | 1,500 × 17.07 % | 256.05 |
| Social Solidarity Contribution | 1,500 × 0.5 % | 7.50 |
| net_after_cnss | 1,500 − 145.20 | 1,354.80 |
| prof_deduction | min(1,354.80 × 10 %, 166.67) = min(135.48, 166.67) | 135.48 |
| taxable_annual | (1,354.80 − 135.48) × 12 = 1,219.32 × 12 | 14,631.84 |
| IRPP (14,631.84): 0–5k=0, 5–10k×15%=750, 10–14.632k×25%=1,158 = 1,908 ÷ 12 | | **159.00** |

### Example 2 — TND 3,000 gross

| Component | Calculation | Amount (TND/month) |
|---|---|---|
| CNSS Employee | 3,000 × 9.68 % | 290.40 |
| CNSS Employer | 3,000 × 17.07 % | 512.10 |
| Social Solidarity Contribution | 3,000 × 0.5 % | 15.00 |
| net_after_cnss | 3,000 − 290.40 | 2,709.60 |
| prof_deduction | min(2,709.60 × 10 %, 166.67) = min(270.96, 166.67) | 166.67 |
| taxable_annual | (2,709.60 − 166.67) × 12 | 30,515.56 |
| IRPP (30,515.56): 0–5k=0, 5–10k×15%=750, 10–20k×25%=2,500, 20–30k×30%=3,000, 30–30.516k×33%=170.1 = 6,420.1 ÷ 12 | | **535.01** |

### Example 3 — TND 6,000 gross

| Component | Calculation | Amount (TND/month) |
|---|---|---|
| CNSS Employee | 6,000 × 9.68 % | 580.80 |
| CNSS Employer | 6,000 × 17.07 % | 1,024.20 |
| Social Solidarity Contribution | 6,000 × 0.5 % | 30.00 |
| taxable_annual | (5,419.20 − 166.67) × 12 | 63,030.36 |
| IRPP (63,030.36): bands to 70k — 0+750+2,500+3,000+3,300+3,600+4,940 = 18,090; remaining 63,030−70,000<0 so total within bands ÷ 12 | actual 0+750+2,500+3,000+3,300+3,600+3,601.5 = 16,751.5 + (63.03−50)k×38% = 18,101.5 ÷ 12 | **1,508.46** |

## Salary structure and components created by setup

`setup.py:setup_tunisia()` creates:

- **Salary structure**: "Tunisia Payroll Template" (currency TND).
- **Income Tax Slab**: "Tunisia IRPP 2025" (TND).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| IRPP | IRPP | Deduction | No | Yes |
| CNSS Employee | CNSSe | Deduction | Yes | No |
| CNSS Employer | CNSSr | Employer Contribution | No | No |
| Social Solidarity Contribution | SSC | Deduction | No | No |

## Reports

- [Tunisia CNSS Remittance](../reports/tunisia-cnss-remittance.md)
- [Tunisia IRPP Remittance](../reports/tunisia-irpp-remittance.md)

## Edge cases and known limitations

1. **DocType default CNSS rate is stale** — `tunisia_payroll_settings.json:52` sets `default: "9.18"` (the pre-2025 rate). The `setup.py:2363` and the calculator fallback (`calculators/tunisia.py:55`) both use **9.68 %** (LF2025, Law 48/2024). A DocType-default-only install will apply 9.18 % rather than 9.68 %. The comment on `compute()` line 23 also incorrectly labels the rate as "9.18%".

2. **Comment/code discrepancy in compute()** — `calculators/tunisia.py:23` comment reads `# CNSS Employee contribution (9.18%)` but the actual rate applied at line 55 is `settings.cnss_employee_rate or 9.68`. This is a stale comment.

3. **No Tunisia employees on site** — No salary slips exist. All figures are from manual calculation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
