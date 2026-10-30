---
title: Namibia
order: 180
---

The Namibia module computes Social Security Commission (SSC) contributions, the Vocational Education and Training (VET) Levy, Employees' Compensation Fund (ECF) contributions, and PAYE income tax — all directly inside the Namibia calculator from bands and rates stored in **Namibia Payroll Settings**. Currency is **NAD** (Namibian Dollar). The statutory authority is the Namibia Revenue Agency (NamRA) for PAYE; Social Security Commission for SSC; Ministry of Higher Education for VET Levy; Social Security Commission for ECF.

![Namibia Payroll Settings form](../images/namibia-settings-01-form.png)

## Settings

Navigate to **Namibia Payroll Settings** (`/app/namibia-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Namibia**. |
| **PAYE Bands** | `paye_bands` | Table → Namibia PAYE Band | Progressive annual PAYE bands (`from_amount`, `to_amount`, `base_tax`, `rate`). Amounts in NAD per year. |
| **SSC Rate** | `ssc_rate` | Percent | SSC contribution rate per side (%). Default **0.9 %**. |
| **SSC Annual Ceiling** | `ssc_annual_ceiling` | Currency | Maximum annual gross subject to SSC (NAD). **Current DB value: NAD 108,000.** See Known Issues. |
| **VET Levy Applicable** | `vet_levy_applicable` | Check | Apply VET Levy when annual payroll exceeds NAD 1,000,000. Default on. |
| **VET Levy Rate** | `vet_levy_rate` | Percent | VET Levy rate on gross payroll (employer only). Default **1 %**. |
| **ECF Risk Sector** | `ecf_risk_sector` | Select | Risk classification for ECF employer rate: `low` (1 %), `medium` (2 %), `high` (3 %), `very_high` (4 %). Default `low`. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### SSC (Social Security Commission)

SSC applies to gross pay up to `ssc_annual_ceiling` per year. Both employee and employer contribute at `ssc_rate`.

- **Monthly SSC ceiling** = `ssc_annual_ceiling / 12`
- **Employee** (`Social Security Employee`): `min(gross, monthly_ceiling) × ssc_rate / 100`
- **Employer** (`Social Security Employer`): `min(gross, monthly_ceiling) × ssc_rate / 100`

At the current DB ceiling of NAD 108,000/year (NAD 9,000/month), the maximum SSC deduction per side per month is **NAD 81.00** (9,000 × 0.9 %).

### VET Levy

The VET Levy is an employer-only contribution on gross salary. It is applicable when `vet_levy_applicable = 1`.

- **Employer** (`VET Levy`): `gross × vet_levy_rate / 100`

### ECF (Employees' Compensation Fund)

ECF is an employer-only contribution. The rate depends on `ecf_risk_sector`:

| Sector | Rate |
|---|---|
| `low` | 1 % |
| `medium` | 2 % |
| `high` | 3 % |
| `very_high` | 4 % |

- **Employer** (`Employees Compensation`): `gross × ecf_rate / 100`

### PAYE

PAYE is computed inside the Namibia calculator from `paye_bands`. Monthly gross is annualised; the annual tax is calculated using a cumulative band formula (`base_tax + (income − from_amount) × rate` for the band containing annual income); the result is divided by 12.

> **Unverified:** The exact PAYE bands currently in the DB were not read in full from the live site; the rates below are from `setup_namibia()` in `setup.py` and may differ from what was loaded initially.

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Namibia", gross, basic)` against live settings (SSC 0.9 %, ceiling NAD 108,000/year; VET 1 %; ECF low = 1 %).

| Gross (NAD/month) | SSC Employee | SSC Employer | VET Levy (empr) | ECF (empr) | Monthly PAYE |
|---|---|---|---|---|---|
| 8,000 | 72.00 | 72.00 | 80.00 | 80.00 | 0.00 |
| 25,000 | 81.00 (cap) | 81.00 (cap) | 250.00 | 250.00 | 5,541.63 |
| 80,000 | 81.00 (cap) | 81.00 (cap) | 800.00 | 800.00 | 41,541.58 |

*SSC cap reached at NAD 9,000/month (NAD 108,000 annual ÷ 12). Employee deduction stays at NAD 81.00 regardless of gross above that point.*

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

## Known Issues

**SSC annual ceiling mismatch:** The DB value for `ssc_annual_ceiling` is **NAD 108,000** (the DocType JSON default). `setup_namibia()` attempts to write NAD 132,000 (per Government Notice 8461, March 2025), but the setup guard fires because bands were already present. The ceiling should be updated to NAD 132,000 (monthly cap NAD 11,000; max SSC per side NAD 99.00/month) by opening **Namibia Payroll Settings** and saving the corrected value. The calculator's own docstring also still references NAD 108,000, matching the current DB state.
