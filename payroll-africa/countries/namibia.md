---
title: Namibia
order: 370
---

The Namibia module computes Social Security Commission (SSC) contributions, the Vocational Education and Training (VET) Levy, Employees' Compensation Fund (ECF) contributions, and PAYE income tax — all directly inside the Namibia calculator from bands and rates stored in **Namibia Payroll Settings**. Currency is **NAD** (Namibian Dollar). The statutory authority is the Namibia Revenue Agency (NamRA) for PAYE; Social Security Commission for SSC; Ministry of Higher Education for VET Levy; Social Security Commission for ECF.

Sources: Deloitte Namibia tax alert 25 Aug 2026; Sage Namibia statutory update Aug 2026; PwC Worldwide Tax Summaries Namibia (reviewed Jul 2026); countrytaxcalc.com.

![Namibia Payroll Settings form](../images/namibia-settings-01-form.png)

## Settings

Navigate to **Namibia Payroll Settings** (`/app/namibia-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Namibia**. |
| **PAYE Bands** | `paye_bands` | Table → Namibia PAYE Band | Progressive annual PAYE bands (`from_amount`, `to_amount`, `base_tax`, `rate`). Amounts in NAD per year. |
| **SSC Rate** | `ssc_rate` | Percent | SSC contribution rate per side (%). Default **0.9 %**. |
| **SSC Annual Ceiling** | `ssc_annual_ceiling` | Currency | Maximum annual gross subject to SSC (NAD). **Default NAD 150,000** (N$12,500/month, effective 1 Sep 2026). Scheduled to step to N$14,000/month (NAD 168,000/year) from March 2027 — see note below. |
| **VET Levy Applicable** | `vet_levy_applicable` | Check | Apply VET Levy when annual payroll exceeds NAD 1,000,000. Default on. |
| **VET Levy Rate** | `vet_levy_rate` | Percent | VET Levy rate on gross payroll (employer only). Default **1 %**. |
| **ECF Risk Sector** | `ecf_risk_sector` | Select | Risk classification for ECF employer rate: `low` (1 %), `medium` (3 %), `high` (5 %), `very_high` (8 %). Default `low`. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### SSC (Social Security Commission)

SSC applies to gross pay up to `ssc_annual_ceiling` per year. Both employee and employer contribute at `ssc_rate`.

- **Monthly SSC ceiling** = `ssc_annual_ceiling / 12`
- **Employee** (`Social Security Employee`): `min(gross, monthly_ceiling) × ssc_rate / 100`
- **Employer** (`Social Security Employer`): `min(gross, monthly_ceiling) × ssc_rate / 100`

At the current ceiling of NAD 150,000/year (NAD 12,500/month), the maximum SSC deduction per side per month is **NAD 112.50** (12,500 × 0.9 %).

> **Scheduled change:** From March 2027 the SSC ceiling is scheduled to increase to N$14,000/month (NAD 168,000/year) per the Deloitte Namibia tax alert (Aug 2026). Update `ssc_annual_ceiling` to 168,000 at that time.

### VET Levy

The VET Levy is an employer-only contribution on gross salary when `vet_levy_applicable = 1`.

- **Employer** (`VET Levy`): `gross × vet_levy_rate / 100`

### ECF (Employees' Compensation Fund)

ECF is an employer-only contribution. The rate depends on `ecf_risk_sector`:

| Sector | Rate |
|---|---|
| `low` | 1 % |
| `medium` | 3 % |
| `high` | 5 % |
| `very_high` | 8 % |

- **Employer** (`Employees Compensation`): `gross × ecf_rate / 100`

### PAYE

PAYE is computed inside the Namibia calculator from `paye_bands`. Monthly gross is annualised; the annual tax is calculated using a cumulative band formula (`base_tax + (income − from_amount) × rate` for the band containing annual income); the result is divided by 12.

**2025/26 PAYE bands (NAD annual income, NamRA schedule):**

| From (NAD/year) | To (NAD/year) | Rate | Base tax at lower bound |
|---:|---:|---:|---:|
| 0 | 100,000 | 0 % | 0 |
| 100,001 | 150,000 | 18 % | 0 |
| 150,001 | 350,000 | 25 % | 9,000 |
| 350,001 | 550,000 | 28 % | 59,000 |
| 550,001 | 850,000 | 30 % | 115,000 |
| 850,001 | 1,550,000 | 32 % | 205,000 |
| 1,550,001 | — | 37 % | 429,000 |

**Verification check:** At annual income NAD 300,000 — tax = 9,000 + (300,000 − 150,000) × 25 % = 9,000 + 37,500 = **46,500** per year → NAD 3,875/month.

## Example Calculations

Verified against live settings (SSC 0.9 %, ceiling NAD 150,000/year = 12,500/month; VET 1 %; ECF low = 1 %; 2025/26 PAYE bands above).

| Gross (NAD/month) | SSC Employee | SSC Employer | VET Levy (empr) | ECF (empr) | Monthly PAYE |
|---|---|---|---|---|---|
| 8,000 | 72.00 | 72.00 | 80.00 | 80.00 | 0.00 |
| 25,000 | 112.50 (cap) | 112.50 (cap) | 250.00 | 250.00 | 3,875.00 |
| 80,000 | 112.50 (cap) | 112.50 (cap) | 800.00 | 800.00 | 20,016.67 |

*SSC cap at NAD 12,500/month (NAD 150,000 annual ÷ 12). Employee deduction capped at NAD 112.50 regardless of gross above that point.*

*PAYE at 25,000 (annual 300,000): band 150,001–350,000 @ 25%, base 9,000 → 9,000 + 150,000 × 25 % = 46,500/yr = 3,875/mo.*

*PAYE at 80,000 (annual 960,000): band 850,001–1,550,000 @ 32%, base 205,000 → 205,000 + (960,000 − 850,000) × 32 % = 205,000 + 35,200 = 240,200/yr = 20,016.67/mo.*

## Salary Structure

`setup_namibia()` creates **Namibia Payroll Template** (NAD):

- `PAYE` — computed by the Namibia calculator
- `Social Security Employee` — employee deduction (`exempted_from_income_tax = 1`)
- `Social Security Employer` — employer statistical component
- `VET Levy` — employer levy
- `Employees Compensation` — employer ECF contribution

## Reports

- [Namibia PAYE Return](../reports/namibia-paye-return.md)
- [Namibia SSC Remittance](../reports/namibia-ssc-remittance.md)
