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
| **Annual Primary Tax Rebate (SZL)** | `tax_rebate_annual` | Currency | Annual primary tax rebate deducted from raw annual PAYE before dividing by 12. Default **SZL 8,200** (SZL 683.33/month). Source: PwC Eswatini (reviewed Mar 2026). |
| **Annual Secondary Tax Rebate — Age 60+ (SZL)** | `tax_rebate_secondary` | Currency | Additional annual rebate for employees aged 60 and over. Default **SZL 2,700**. Applied automatically when the employee's date of birth gives age ≥ 60. Total rebate = SZL 10,900/year. Sources: PwC Eswatini (Mar 2026); Teamed (Oct 2026). |
| **ENPF Rate (Employee & Employer)** | `enpf_rate` | Percent | ENPF contribution rate applied to both sides (% of gross). Default **5 %**. |
| **ENPF Monthly Cap — Total Both Sides (SZL)** | `enpf_cap_total` | Currency | Combined monthly ENPF cap for employee + employer (SZL). Default **430** (SZL 215 per side, effective 1 Jan 2026). Scheduled step to SZL 460 (SZL 230/side) from 2027. |
| **Skills Development Levy Rate** | `sdl_rate` | Percent | SDL rate on gross (employer only). JSON default 0.2 %; `setup_eswatini()` writes **1 %**. |
| **Eswatini Tax Bands** | `paye_bands` | Table → Eswatini PAYE Band | Reference bands only; the calculator uses hardcoded bands. See PAYE section. |

**Permissions:** System Manager — full. HR Manager — read and write.

> **Unverified:** `sdl_rate` — the JSON default is 0.2 % but `setup_eswatini()` seeds 1 %. The actual SDL rate has not been confirmed from a primary statutory source. Verify against the Skills Development Levy Act or an ERS circular before relying on this value.

## Deductions Calculated

### ENPF

ENPF contributions are computed on gross pay. The `enpf_cap_total` field is the combined cap for both sides; per-side cap = `enpf_cap_total / 2`.

- **Employee** (`ENPF Employee`): `min(gross × enpf_rate / 100, enpf_cap_total / 2)`
- **Employer** (`ENPF Employer`): `min(gross × enpf_rate / 100, enpf_cap_total / 2)`

At the default cap of SZL 430 total (SZL 215 per side, effective 1 Jan 2026, per Legal Notice 5 of 2025): the cap is reached when `gross × 5 % ≥ 215`, i.e. gross ≥ **SZL 4,300/month**.

> **Scheduled change:** From 2027 the ENPF cap is scheduled to increase to SZL 460 total (SZL 230 per side), with a wage ceiling of SZL 4,600. Update `enpf_cap_total` to 460 at that time.

The ENPF employee contribution is deducted from gross **before** computing PAYE taxable income.

### SDL

SDL is an employer-only levy. The calculator reads `sdl_rate` from settings; if it is zero it falls back to 1 %.

- **Employer** (`Skills Development Levy`): `gross × sdl_rate / 100`

> **Unverified:** The SDL rate — see settings table note above.

### PAYE

PAYE is computed from **hardcoded annual bands** in the calculator. The process:

1. `taxable = max(gross − enpf_employee, 0)` — ENPF is pre-PAYE.
2. Annual taxable = `taxable × 12`.
3. Apply hardcoded cumulative bands:

| Annual SZL | Formula |
|---|---|
| 0 – 100,000 | `annual × 20 %` |
| 100,001 – 150,000 | `20,000 + (annual − 100,000) × 25 %` |
| 150,001 – 200,000 | `32,500 + (annual − 150,000) × 30 %` |
| 200,001+ | `47,500 + (annual − 200,000) × 33 %` |

4. Subtract annual rebate: `annual_paye = max(annual_paye − tax_rebate_annual [− tax_rebate_secondary if age ≥ 60], 0)`.
5. Monthly PAYE = `annual_paye / 12`.

The primary rebate of SZL 8,200/year offsets tax up to approximately SZL 41,000/year (SZL 3,417/month). Employees aged 60 or over receive an additional SZL 2,700/year rebate (total SZL 10,900/year), offsetting tax up to approximately SZL 54,500/year. The calculator reads the employee's date of birth from the Employee record at slip time; if no date of birth is recorded, only the primary rebate is applied.

## Example Calculations

Verified against live settings (ENPF 5 %, cap SZL 430 total / SZL 215 per side; SDL 1 %; primary rebate SZL 8,200).

| Gross (SZL/month) | ENPF Employee | ENPF Employer | SDL (empr) | Monthly PAYE (under 60) | Total employee deductions |
|---|---|---|---|---|---|
| 5,000 | 215.00 (cap) | 215.00 (cap) | 50.00 | 273.67 | 488.67 |
| 15,000 | 215.00 (cap) | 215.00 (cap) | 150.00 | 2,710.50 | 2,925.50 |
| 30,000 | 215.00 (cap) | 215.00 (cap) | 300.00 | 7,604.05 | 7,819.05 |

*PAYE derivation for SZL 5,000/month (under 60): taxable = 4,785 (5,000 − 215 ENPF); annual = 57,420; raw tax = 57,420 × 20 % = 11,484; minus primary rebate 8,200 = 3,284; monthly = 273.67.*

*PAYE for SZL 5,000/month, employee aged 60+: raw = 11,484; minus 8,200 + 2,700 = 10,900; net = 584; monthly = 48.67.*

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

No outstanding statutory limitations. See the `> **Unverified:**` notes above regarding the SDL rate.
