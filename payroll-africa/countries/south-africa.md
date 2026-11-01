---
title: South Africa
order: 460
---

The South Africa module computes UIF (Unemployment Insurance Fund), SDL (Skills Development Levy), and PAYE income tax directly from progressive annual bands and rate fields in **South Africa Payroll Settings**. Currency is **ZAR** (South African Rand). The statutory authority is the South African Revenue Service (SARS), with UIF administered by the Department of Employment and Labour and SDL by the Department of Higher Education and Training.

![South Africa Payroll Settings form](../images/south-africa-settings-01-form.png)

## Settings

Navigate to **South Africa Payroll Settings** (`/app/south-africa-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable South Africa**. |
| **Threshold (Under 65)** | `threshold_under_65` | Currency | Annual gross income below which no PAYE is due (employees under 65). Default **R 95,750**. |
| **Threshold (65–74)** | `threshold_65_74` | Currency | Annual tax threshold for employees aged 65–74. Default **R 148,217**. |
| **Threshold (75+)** | `threshold_75_plus` | Currency | Annual tax threshold for employees aged 75 and over. Default **R 165,689**. |
| **Primary Rebate** | `rebate_primary` | Currency | Annual tax rebate for all taxpayers. Default **R 17,235**. |
| **Secondary Rebate** | `rebate_secondary` | Currency | Additional annual rebate for employees aged 65+. Default **R 9,444**. |
| **Tertiary Rebate** | `rebate_tertiary` | Currency | Additional annual rebate for employees aged 75+. Default **R 3,145**. |
| **Medical Tax Credit** | `medical_tax_credit` | Currency | Monthly medical scheme tax credit to deduct from PAYE. Default **0**. |
| **PAYE Bands** | `paye_bands` | Table → South Africa PAYE Band | Progressive annual bands (`from_amount`, `to_amount`, `base_tax`, `rate`). See below. |
| **UIF Rate** | `uif_rate` | Percent | UIF contribution rate per side. Default **1 %**. |
| **UIF Ceiling** | `uif_ceiling` | Currency | Maximum monthly gross subject to UIF. Default **R 17,712**. |
| **SDL Applicable** | `sdl_applicable` | Check | Apply SDL when annual payroll exceeds R 500,000. Default on. |
| **SDL Rate** | `sdl_rate` | Percent | SDL rate on gross salary (employer only). Default **1 %**. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### UIF

UIF applies to gross pay up to `uif_ceiling` per month. Employee and employer each contribute `uif_rate`.

- **Employee** (`UIF Employee`): `min(gross, uif_ceiling) × uif_rate / 100`
- **Employer** (`UIF Employer`): `min(gross, uif_ceiling) × uif_rate / 100`

The employee UIF contribution carries `exempted_from_income_tax = 1` (deductible before PAYE per SARS practice).

At the default rate and ceiling: maximum monthly UIF per side = R 177.12.

### SDL

SDL is an employer-only levy applied to gross pay. It is collected by SARS on behalf of SETA.

- **Employer** (`SDL`): `gross × sdl_rate / 100` (when `sdl_applicable = 1`)

SDL does not reduce employee taxable income.

### PAYE

PAYE is computed inside the South Africa calculator using the `paye_bands`, rebates, and age thresholds from settings. The process:

1. Annual taxable income = `(gross − uif_employee) × 12`.
2. If annual taxable income is below the applicable age threshold, PAYE = 0.
3. `_sars_tax_formula(annual_taxable)` finds the matching PAYE band and returns `base_tax + (annual_taxable − lower_limit) × marginal_rate`. `base_tax` is applied once for the matching band only.
4. The annual primary rebate (plus secondary/tertiary for 65+/75+) is subtracted from the raw annual tax.
5. The monthly medical tax credit is subtracted (×12 converted to monthly).
6. Result is divided by 12 for the monthly deduction.

**PAYE bands in DB (annual ZAR) — verified from live settings:**

| From (ZAR/year) | To (ZAR/year) | Base Tax (ZAR) | Rate |
|---|---|---|---|
| 0 | 237,100 | 0 | 18 % |
| 237,101 | 370,500 | 42,678 | 26 % |
| 370,501 | 512,800 | 77,362 | 31 % |
| 512,801 | 673,000 | 121,475 | 36 % |
| 673,001 | 857,900 | 179,147 | 39 % |
| 857,901 | 1,817,000 | 251,258 | 41 % |
| 1,817,001 | — | 644,489 | 45 % |

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("South Africa", gross, basic)` against live settings (UIF 1 %, ceiling R 17,712; SDL 1 %; rebate R 17,235; under-65 threshold R 95,750).

| Gross (ZAR/month) | UIF Employee | UIF Employer | SDL (empr) | Monthly PAYE |
|---|---|---|---|---|
| 10,000 | 100.00 | 100.00 | 100.00 | 345.75 |
| 30,000 | 177.12 (cap) | 177.12 (cap) | 300.00 | 4,737.01 |
| 80,000 | 177.12 (cap) | 177.12 (cap) | 800.00 | 22,917.68 |

*Derivation for ZAR 30,000/month: annual taxable = (30,000 − 177.12) × 12 ≈ 357,875; falls in band 237,101–370,500 (base tax 42,678 + 120,775 × 26 % = 73,979); minus rebate 17,235 = 56,744; ÷ 12 = 4,737/month.*

## Salary Structure

`setup_south_africa()` creates **South Africa Payroll Template** (ZAR):

- `PAYE` — computed by the South Africa calculator
- `UIF Employee` — employee deduction (`exempted_from_income_tax = 1`)
- `UIF Employer` — employer statistical component
- `SDL` — employer levy

## Reports

- [South Africa PAYE Remittance](../reports/south-africa-paye-remittance.md)
- [South Africa UIF Remittance](../reports/south-africa-uif-remittance.md)

