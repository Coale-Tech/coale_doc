---
title: Eswatini
order: 180
---

The Eswatini module computes ENPF (Eswatini National Provident Fund) contributions, the Skills Development Levy (SDL), and PAYE income tax — all directly inside the Eswatini calculator. Currency is **SZL** (Swazi Lilangeni). The statutory authority is the Eswatini Revenue Authority (SRA) for PAYE; the ENPF Board for provident fund contributions.

![Eswatini Payroll Settings form](../images/eswatini-settings-01-form.png)

## Settings

Navigate to **Eswatini Payroll Settings** (`/app/eswatini-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. JSON default `2025-01-01`; `setup_eswatini()` writes `2026-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Eswatini**. |
| **Annual Primary Tax Rebate (SZL)** | `tax_rebate_annual` | Currency | Annual rebate deducted from raw annual PAYE before dividing by 12. Default **SZL 8,200** (SZL 683.33/month). Current DB value: **SZL 8,200**. |
| **ENPF Rate (Employee & Employer)** | `enpf_rate` | Percent | ENPF contribution rate applied to both sides (% of gross). Default **5 %**. |
| **ENPF Monthly Cap — Total Both Sides (SZL)** | `enpf_cap_total` | Currency | Combined monthly ENPF cap for employee + employer (SZL). Default **400** (SZL 200 per side). Current DB value: **400**. |
| **Skills Development Levy Rate** | `sdl_rate` | Percent | SDL rate on gross (employer only). JSON default 0.2 %; `setup_eswatini()` writes **1 %**. Current DB value: **1 %**. |
| **Eswatini Tax Bands** | `paye_bands` | Table → Eswatini PAYE Band | Reference bands only; the calculator uses hardcoded bands. See PAYE section. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### ENPF

ENPF contributions are computed on gross pay. The `enpf_cap_total` field is the combined cap for both sides; per-side cap = `enpf_cap_total / 2`.

- **Employee** (`ENPF Employee`): `min(gross × enpf_rate / 100, enpf_cap_total / 2)`
- **Employer** (`ENPF Employer`): `min(gross × enpf_rate / 100, enpf_cap_total / 2)`

At the default cap of SZL 400 total (SZL 200 per side, the 2025 rate): the cap is reached when `gross × 5 % ≥ 200`, i.e. gross ≥ **SZL 4,000/month**. For 2026 the total cap increases to SZL 430 (SZL 215 per side).

The ENPF employee contribution is deducted from gross **before** computing PAYE taxable income.

### SDL

SDL is an employer-only levy. The calculator applies `sdl_rate` from settings; if `sdl_rate` is zero it falls back to 1 %.

- **Employer** (`Skills Development Levy`): `gross × sdl_rate / 100`

At the current DB rate of **1 %**: SDL = gross × 1 %.

### PAYE

PAYE is computed from **hardcoded annual bands** in the calculator (the `paye_bands` settings table is not used for computation). The process:

1. `taxable = max(gross − enpf_employee, 0)` — ENPF is pre-PAYE.
2. Annual taxable = `taxable × 12`.
3. Apply hardcoded cumulative bands:

| Annual SZL | Formula |
|---|---|
| 0 – 100,000 | `annual × 20 %` |
| 100,001 – 150,000 | `20,000 + (annual − 100,000) × 25 %` |
| 150,001 – 200,000 | `32,500 + (annual − 150,000) × 30 %` |
| 200,001+ | `47,500 + (annual − 200,000) × 33 %` |

4. Subtract annual rebate: `annual_paye = max(annual_paye − tax_rebate_annual, 0)`.
5. Monthly PAYE = `annual_paye / 12`.

Note: there is no zero-rate band; all income is subject to PAYE from the first lilangeni, but the rebate of SZL 8,200/year offsets the tax up to approximately SZL 41,000/year (SZL 3,417/month).

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Eswatini", gross, basic)` against live settings (ENPF 5 %, cap SZL 400 total / 200 per side; SDL 1 %; annual rebate SZL 8,200).

| Gross (SZL/month) | ENPF Employee | ENPF Employer | SDL (empr) | Monthly PAYE | Total employee deductions |
|---|---|---|---|---|---|
| 5,000 | 200.00 (cap) | 200.00 (cap) | 50.00 | 276.67 | 476.67 |
| 15,000 | 200.00 (cap) | 200.00 (cap) | 150.00 | 2,715.00 | 2,915.00 |
| 30,000 | 200.00 (cap) | 200.00 (cap) | 300.00 | 7,609.00 | 7,809.00 |

*PAYE derivation for SZL 5,000/month: taxable = 4,800 (5,000 − 200 ENPF); annual = 57,600; raw tax = 57,600 × 20 % = 11,520; minus rebate 8,200 = 3,320; monthly = 276.67.*

## Salary Structure

`setup_eswatini()` creates **Eswatini Payroll Template** (SZL):

- `PAYE` — computed by the Eswatini calculator
- `ENPF Employee` — employee deduction (pre-PAYE)
- `ENPF Employer` — employer statistical component
- `Skills Development Levy` — employer levy

## Reports

- [Eswatini PAYE Return](../reports/eswatini-paye-return.md)
- [Eswatini ENPF Remittance](../reports/eswatini-enpf-remittance.md)

## Known Limitations

**Secondary rebate not implemented:** The SRA provides an additional annual rebate for employees aged 60 and over. This rebate is not computed by the Eswatini calculator; there is no settings field to configure it. All employees are taxed using only the primary rebate (`tax_rebate_annual`), regardless of age.
