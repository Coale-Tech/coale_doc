---
title: Egypt
order: 150
---

Egypt uses the Egyptian Pound (EGP). The calculator covers the four mandatory statutory regimes: social insurance (NOSI), health insurance, the Martyrs Fund levy, and progressive personal income tax (PIT). Rates reflect Law 7/2024 and the 2025/2026 Egyptian Tax Authority (ETA) schedule.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| Social Insurance Employee | Employee | Gross pay | 11 % on gross up to EGP 16,700/month | `social_insurance_employee_rate`, ceiling `social_insurance_ceiling` |
| Social Insurance Employer | Employer | Gross pay | 18.75 % on gross up to EGP 16,700/month | `social_insurance_employer_rate`, ceiling `social_insurance_ceiling` |
| Health Insurance Employee | Employee | Gross pay | 1 % of gross (no cap) | `health_insurance_employee_rate` |
| Health Insurance Employer | Employer | Gross pay | 3.25 % of gross (no cap) | `health_insurance_employer_rate` |
| Martyrs Fund | Employee | Gross pay | 0.05 % of gross (hardcoded; no settings field) | — |
| Income Tax | Employee | Annual taxable income | Progressive 0–27.5 % on annual taxable (see bands below) | `income_tax_bands` child table; `personal_exemption`, `number_of_dependents`, `dependent_deduction` |

## Settings

**Egypt Payroll Settings** is a singleton DocType (`issingle: 1`). Navigate to it at `/desk/egypt-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Egypt deductions are active |
| Social Insurance Employee Rate | `social_insurance_employee_rate` | Percent | 11 | Employee SI rate on gross salary |
| Social Insurance Employer Rate | `social_insurance_employer_rate` | Percent | 18.75 | Employer SI rate on gross salary |
| Social Insurance Ceiling | `social_insurance_ceiling` | Currency | 16,700 | Monthly gross cap for SI (EGP) |
| Health Insurance Employee Rate | `health_insurance_employee_rate` | Percent | 1 | Employee health insurance rate |
| Health Insurance Employer Rate | `health_insurance_employer_rate` | Percent | 3.25 | Employer health insurance rate |
| Personal Exemption | `personal_exemption` | Currency | 15,000 | Annual personal tax exemption (EGP) — **see edge case below** |
| Number of Dependents | `number_of_dependents` | Int | 0 | Dependents for tax deduction |
| Max Dependents | `max_dependents` | Int | 3 | Maximum dependents allowed |
| Dependent Deduction | `dependent_deduction` | Currency | 3,000 | Annual deduction per dependent (EGP) |
| Income Tax Bands | `income_tax_bands` | Table → Egypt PAYE Band | (see below) | Progressive IT brackets (annual EGP) |

### Income Tax Bands child table — seeded rows

| From (EGP/year) | To (EGP/year) | Rate % |
|---|---|---|
| 0 | 40,000 | 0 |
| 40,001 | 55,000 | 10 |
| 55,001 | 70,000 | 15 |
| 70,001 | 200,000 | 20 |
| 200,001 | 400,000 | 22.5 |
| 400,001 | 1,200,000 | 25 |
| 1,200,001 | 0 (unbounded) | 27.5 |

## How income tax is computed

The calculator (`calculators/egypt.py`) follows these steps every month:

1. **Social-insurance base** — `min(gross, si_ceiling)` then applies employee SI rate (11 %).
2. **Health insurance** — `gross × 1 %` (no cap).
3. **Martyrs Fund** — `gross × 0.05 %` (hardcoded).
4. **Annual deductions** — `(si_emp + health_emp + martyrs) × 12`.
5. **Dependent deduction** — `min(number_of_dependents, max_dependents) × dependent_deduction`.
6. **Annual taxable income** — `max(gross × 12 − annual_deductions − personal_exemption − dependent_deduction, 0)`.
7. **Progressive IT** — applies `income_tax_bands` (or hardcoded fallback if table is empty) to annual taxable income; divides by 12 for the monthly deduction.

The Income Tax Slab **Egypt IT 2025** (currency EGP) is also created by `setup.py` with identical bands and linked to the Salary Structure for HRMS's own PAYE engine; the calculator reads the `income_tax_bands` child table directly.

## Worked examples

All examples use default settings: `personal_exemption = 20,000` (as set by `setup.py` — see edge case), `number_of_dependents = 0`, `si_ceiling = 16,700`. Calculated without a salary slip; output from `calculate_deductions("egypt", gross, gross*0.7)` reproduced by manual calculation.

### Example 1 — EGP 5,000 gross

| Component | Calculation | Amount (EGP/month) |
|---|---|---|
| Social Insurance Employee | min(5,000, 16,700) × 11 % | 550.00 |
| Health Insurance Employee | 5,000 × 1 % | 50.00 |
| Martyrs Fund | 5,000 × 0.05 % | 2.50 |
| Annual taxable | (5,000 × 12) − (550 + 50 + 2.5) × 12 − 20,000 | 32,770 |
| Income Tax | 32,770 ≤ 40,000 → 0 ÷ 12 | **0.00** |
| Social Insurance Employer | min(5,000, 16,700) × 18.75 % | 937.50 |
| Health Insurance Employer | 5,000 × 3.25 % | 162.50 |

### Example 2 — EGP 15,000 gross

| Component | Calculation | Amount (EGP/month) |
|---|---|---|
| Social Insurance Employee | min(15,000, 16,700) × 11 % | 1,650.00 |
| Health Insurance Employee | 15,000 × 1 % | 150.00 |
| Martyrs Fund | 15,000 × 0.05 % | 7.50 |
| Annual taxable | 15,000 × 12 − (1,807.50 × 12) − 20,000 | 138,310 |
| Income Tax (annual 138,310) | 0–40k@0% + 40–55k@10% + 55–70k@15% + 70–138.31k@20% = 1,500+2,250+13,662 = 17,412 ÷ 12 | **1,451.00** |
| Social Insurance Employer | min(15,000, 16,700) × 18.75 % | 2,812.50 |
| Health Insurance Employer | 15,000 × 3.25 % | 487.50 |

### Example 3 — EGP 30,000 gross

| Component | Calculation | Amount (EGP/month) |
|---|---|---|
| Social Insurance Employee | min(30,000, 16,700) × 11 % = 16,700 × 11 % | 1,837.00 |
| Health Insurance Employee | 30,000 × 1 % | 300.00 |
| Martyrs Fund | 30,000 × 0.05 % | 15.00 |
| Annual taxable | 30,000 × 12 − (2,152 × 12) − 20,000 | 314,176 |
| Income Tax (annual 314,176) | bands 0–40k=0, 40–55k=1,500, 55–70k=2,250, 70–200k=26,000, 200–314.176k@22.5% = 25,689.60 = 55,439.60 ÷ 12 | **4,619.97** |
| Social Insurance Employer | 16,700 × 18.75 % | 3,131.25 |
| Health Insurance Employer | 30,000 × 3.25 % | 975.00 |

## Salary structure and components created by setup

`setup.py:setup_egypt()` creates:

- **Salary structure**: "Egypt Payroll Template" (currency EGP) containing all six components below.
- **Income Tax Slab**: "Egypt IT 2025" (EGP, same bands as settings table).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| Income Tax | IT | Deduction | No | Yes |
| Social Insurance Employee | SICe | Deduction | Yes | No |
| Social Insurance Employer | SICr | Employer Contribution | No | No |
| Health Insurance Employee | HIe | Deduction | No | No |
| Health Insurance Employer | HIr | Employer Contribution | No | No |
| Martyrs Fund | MF | Deduction | No | No |

## Reports

- [Egypt Income Tax Return](../reports/egypt-income-tax-return.md)
- [Egypt Social Insurance Remittance](../reports/egypt-social-insurance-remittance.md)

## Edge cases and known limitations

1. **`personal_exemption` default mismatch** — `egypt_payroll_settings.json:108` sets the DocType default to **EGP 15,000**, but `setup.py:1963` sets the live record to **EGP 20,000** (Law 7/2024). The calculator fallback (line 60) also uses 20,000. A fresh install that runs `setup_egypt()` will have 20,000; the DocType JSON field description shows 15,000 as the stale default. **Impact**: a site that resets or re-creates the settings without running setup will use 15,000.

2. **Martyrs Fund is hardcoded** — The 0.05 % rate is `gross * 0.0005` in `calculators/egypt.py:52`; there is no corresponding settings field to override it without modifying the source.

3. **No employees on site** — The sample site has no Egypt employees or salary slips. All figures above are from manual calculation against the code. Run `calculate_deductions("egypt", gross, basic)` for ad-hoc verification.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Salary Slip Custom Fields](../reference/salary-slip-custom-fields.md)
