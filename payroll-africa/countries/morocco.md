---
title: Morocco
order: 350
---

Morocco uses the Moroccan Dirham (MAD). The calculator implements the two main statutory regimes: CNSS social-security contributions and IR (Impôt sur le Revenu) progressive income tax, including the 2026 Finance Law (LF 50-25) family-allowance update. Rates are sourced from the DGI (Direction Générale des Impôts) and CNSS.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | Gross pay (capped + uncapped) | 4.48 % on gross up to MAD 6,000/month **plus** 2.26 % on full gross | `cnss_capped_rate`, `cnss_ceiling`, `cnss_uncapped_rate` |
| CNSS Employer | Employer | Gross pay (capped + uncapped) | 8.6 % on gross up to MAD 6,000/month **plus** 4.11 % on full gross | `cnss_employer_capped_rate`, `cnss_ceiling`, `cnss_employer_uncapped_rate` |
| IR | Employee | Net taxable (after CNSS, professional deduction, annual exemption) | Progressive 0–37 % (annual) | `ir_bands`, `professional_deduction_rate`, `professional_deduction_ceiling`, `annual_exemption`, `dependent_allowance` |

## Settings

**Morocco Payroll Settings** is a singleton DocType. Navigate to `/desk/morocco-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Morocco deductions are active |
| CNSS Capped Rate | `cnss_capped_rate` | Percent | 4.48 | Employee pension/unemployment rate on capped salary |
| CNSS Uncapped Rate | `cnss_uncapped_rate` | Percent | 2.26 | Employee AMO health rate on full gross |
| CNSS Ceiling | `cnss_ceiling` | Currency | 6,000 | Monthly gross cap for capped CNSS (MAD) |
| Employer Capped Rate | `cnss_employer_capped_rate` | Percent | 8.6 | Employer rate on capped salary portion |
| Employer Uncapped Rate | `cnss_employer_uncapped_rate` | Percent | 4.11 | Employer rate on uncapped salary portion |
| Professional Deduction Rate | `professional_deduction_rate` | Percent | 20 | Professional expense deduction rate on net-after-CNSS salary |
| Professional Deduction Ceiling | `professional_deduction_ceiling` | Currency | 2,500 | Monthly cap on professional expense deduction (MAD) |
| Annual Exemption | `annual_exemption` | Currency | 40,000 | Annual tax exemption amount (MAD) |
| Number of Dependents | `number_of_dependents` | Int | 0 | Dependents for family-allowance reduction |
| Max Dependents for Allowance | `max_dependents_for_allowance` | Int | 6 | Maximum dependents eligible for allowance |
| Dependent Allowance | `dependent_allowance` | Currency | 500 | Annual family-allowance per dependent (MAD) — **see edge case** |
| IR Bands | `ir_bands` | Table → Morocco PAYE Band | (see below) | Progressive IR brackets (annual MAD) |

### IR Bands child table — seeded rows

Seeded by `setup.py:_create_morocco_settings()` (LF 2026 rates):

| From (MAD/year) | To (MAD/year) | Rate % |
|---|---|---|
| 0 | 40,000 | 0 |
| 40,001 | 60,000 | 10 |
| 60,001 | 80,000 | 20 |
| 80,001 | 100,000 | 30 |
| 100,001 | 180,000 | 34 |
| 180,001 | 0 (unbounded) | 37 |

## How income tax (IR) is computed

`calculators/morocco.py:_compute_ir()` follows five steps per month:

1. **Deduct CNSS employee total** — `net_after_cnss = gross − cnss_total_emp`.
2. **Professional expense deduction** — `min(net_after_cnss × 20 %, 2,500)` (monthly cap).
3. **Monthly exemption** — `annual_exemption ÷ 12 = 40,000 ÷ 12 ≈ 3,333.33`.
4. **Annual taxable income** — `max(net_after_cnss − prof_deduction − monthly_exemption, 0) × 12`.
5. **Apply progressive IR** — uses `ir_bands` table (falls back to `_ir_hardcoded` if table is empty); then subtracts the annual family-allowance credit `(min(deps, 6) × dep_allowance × 12)` before dividing by 12 for the monthly amount.

The Income Tax Slab **Morocco IR 2025** (currency MAD) is also created by `setup.py` with identical bands.

## Worked examples

All examples use default settings as seeded by `setup.py`: `cnss_ceiling=6,000`, rates as above, `annual_exemption=40,000`, `professional_deduction_ceiling=2,500`, `number_of_dependents=0`, `dependent_allowance=600` (2026 rate set by setup.py). No salary slips exist for Morocco; figures from manual calculation.

### Example 1 — MAD 5,000 gross

| Component | Calculation | Amount (MAD/month) |
|---|---|---|
| CNSS capped | min(5,000, 6,000) × 4.48 % | 224.00 |
| CNSS uncapped (AMO) | 5,000 × 2.26 % | 113.00 |
| **CNSS Employee total** | | **337.00** |
| CNSS Employer (capped) | 5,000 × 8.6 % | 430.00 |
| CNSS Employer (uncapped) | 5,000 × 4.11 % | 205.50 |
| **CNSS Employer total** | | **635.50** |
| net_after_cnss | 5,000 − 337 | 4,663 |
| prof_deduction | min(4,663 × 20 %, 2,500) | 932.60 |
| monthly_exemption | 40,000 ÷ 12 | 3,333.33 |
| taxable_monthly | max(4,663 − 932.60 − 3,333.33, 0) | 397.07 |
| taxable_annual | 397.07 × 12 | 4,764.84 |
| IR | 4,764.84 ≤ 40,000 → 0 | **0.00** |

### Example 2 — MAD 15,000 gross

| Component | Calculation | Amount (MAD/month) |
|---|---|---|
| CNSS capped | min(15,000, 6,000) × 4.48 % = 6,000 × 4.48 % | 268.80 |
| CNSS uncapped (AMO) | 15,000 × 2.26 % | 339.00 |
| **CNSS Employee total** | | **607.80** |
| CNSS Employer (capped) | 6,000 × 8.6 % | 516.00 |
| CNSS Employer (uncapped) | 15,000 × 4.11 % | 616.50 |
| **CNSS Employer total** | | **1,132.50** |
| net_after_cnss | 15,000 − 607.80 | 14,392.20 |
| prof_deduction | min(14,392.20 × 20 %, 2,500) = min(2,878.44, 2,500) | 2,500.00 |
| monthly_exemption | 40,000 ÷ 12 | 3,333.33 |
| taxable_monthly | 14,392.20 − 2,500 − 3,333.33 | 8,558.87 |
| taxable_annual | 8,558.87 × 12 | 102,706.44 |
| IR annual (102,706): 0–40k=0, 40–60k×10%=2,000, 60–80k×20%=4,000, 80–100k×30%=6,000, 100–102.706k×34%=920 | total = 12,920 ÷ 12 | **1,076.67** |

### Example 3 — MAD 30,000 gross

| Component | Calculation | Amount (MAD/month) |
|---|---|---|
| CNSS Employee | 6,000 × 4.48 % + 30,000 × 2.26 % | 268.80 + 678 = **946.80** |
| CNSS Employer | 6,000 × 8.6 % + 30,000 × 4.11 % | 516 + 1,233 = **1,749.00** |
| net_after_cnss | 30,000 − 946.80 | 29,053.20 |
| prof_deduction | min(29,053.20 × 20 %, 2,500) | 2,500.00 |
| taxable_annual | (29,053.20 − 2,500 − 3,333.33) × 12 | 278,638.44 |
| IR annual: 0–40k=0, 40–60k=2,000, 60–80k=4,000, 80–100k=6,000, 100–180k×34%=27,200, 180–278.638k×37%=36,496 | total = 75,696 ÷ 12 | **6,308.00** |

## Salary structure and components created by setup

`setup.py:setup_morocco()` creates:

- **Salary structure**: "Morocco Payroll Template" (currency MAD).
- **Income Tax Slab**: "Morocco IR 2025" (MAD).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| IR | IR | Deduction | No | Yes |
| CNSS Employee | CNSSe | Deduction | Yes | No |
| CNSS Employer | CNSSr | Employer Contribution | No | No |

## Reports

- [Morocco CNSS Remittance](../reports/morocco-cnss-remittance.md)
- [Morocco IR Remittance](../reports/morocco-ir-remittance.md)

## Edge cases and known limitations

1. **`dependent_allowance` default vs. seeded value** — The DocType JSON (`morocco_payroll_settings.json:155`) has `default: "500"` (MAD 500/dependent/year), but `setup.py:2273` seeds the record at **MAD 600** with comment `# LF 50-25 (2026)`. The calculator fallback (`settings.dependent_allowance or 600`) also uses 600. A DocType-default-only install (without running `setup_morocco()`) will apply MAD 500 instead of MAD 600.

2. **`_apply_ir_bands` docstring vs. actual hardcoded bands** — `calculators/morocco.py:129` documents the band boundary as "100,001–**150,000**: 34 %" and "Over **150,000**: 37 %", but the actual `_ir_hardcoded` function (line 163) and the seeded table both use **180,000** as the boundary. The docstring is wrong; the table and hardcoded code are consistent.

3. **Professional deduction ceiling is monthly** — `professional_deduction_ceiling` (default MAD 2,500) is a **monthly** cap; the DocType description says "Monthly cap on professional expense deduction (MAD)" which is correct. Do not enter the annual amount (MAD 30,000) in this field.

4. **No Morocco employees on site** — No salary slips exist. All figures are from manual calculation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
