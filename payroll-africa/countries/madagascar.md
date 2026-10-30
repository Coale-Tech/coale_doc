---
title: Madagascar
order: 190
---

The Madagascar module computes CNaPS (Caisse Nationale de Prévoyance Sociale) contributions, health insurance contributions, the FMFP (Fonds de Formation Professionnelle) training levy, and IRSA (Impôt sur les Revenus Salariaux et Assimilés) income tax — all directly inside the Madagascar calculator. Currency is **MGA** (Malagasy Ariary). The statutory authority is the Direction Générale des Impôts (DGI) for IRSA; CNaPS for social contributions.

![Madagascar Payroll Settings form](../images/madagascar-settings-01-form.png)

## Settings

Navigate to **Madagascar Payroll Settings** (`/app/madagascar-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Madagascar**. |
| **CNaPS Employee Rate** | `cnaps_employee_rate` | Percent | CNaPS employee contribution (% of capped gross). Default **1 %**. |
| **CNaPS Employer Rate** | `cnaps_employer_rate` | Percent | CNaPS employer contribution (% of capped gross). Default **13 %**. |
| **CNaPS Annual Ceiling** | `cnaps_annual_ceiling` | Currency | Maximum annual gross subject to CNaPS (MGA). Default **2,101,440**. |
| **Health Employee Rate** | `health_employee_rate` | Percent | Health insurance employee rate (% of capped gross). Default **1 %**. |
| **Health Employer Rate** | `health_employer_rate` | Percent | Health insurance employer rate (% of capped gross). Default **5 %**. |
| **FMFP Rate** | `fmfp_rate` | Percent | FMFP training levy rate (% of gross, employer only, no ceiling). Default **1 %**. |
| **IRSA Bands** | `irsa_bands` | Table → Madagascar IRSA Band | Progressive monthly IRSA bands (`from_amount`, `to_amount`, `rate`). |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### CNaPS

CNaPS contributions apply to gross pay up to `cnaps_annual_ceiling` per year. Monthly cap = `cnaps_annual_ceiling / 12`.

- **Employee** (`CNaPS Employee`): `min(gross, monthly_ceiling) × cnaps_employee_rate / 100`
- **Employer** (`CNaPS Employer`): `min(gross, monthly_ceiling) × cnaps_employer_rate / 100`

At the default annual ceiling of MGA 2,101,440/year (MGA 175,120/month):
- Maximum employee CNaPS: **MGA 1,751.20/month** (175,120 × 1 %)
- Maximum employer CNaPS: **MGA 22,765.60/month** (175,120 × 13 %)

### Health Insurance

Health insurance contributions use the same ceiling as CNaPS.

- **Employee** (`Health Insurance Employee`): `min(gross, monthly_ceiling) × health_employee_rate / 100`
- **Employer** (`Health Insurance Employer`): `min(gross, monthly_ceiling) × health_employer_rate / 100`

### FMFP (Training Levy)

FMFP is an employer-only levy applied to **total gross pay** with no ceiling.

- **Employer** (`FMFP Training Fund`): `gross × fmfp_rate / 100`

### IRSA (Income Tax)

IRSA is computed from the `irsa_bands` child table. Computation is monthly (not annualised). The calculator applies the progressive bands directly to monthly taxable gross.

**IRSA bands (monthly MGA) — from setup.py `_create_madagascar_irsa_slab()`:**

| From (MGA/month) | To (MGA/month) | Rate |
|---|---|---|
| 0 | 350,000 | 0 % |
| 350,001 | 400,000 | 5 % |
| 400,001 | 500,000 | 10 % |
| 500,001 | 600,000 | 15 % |
| 600,001 | 2,000,000 | 20 % |
| 2,000,001 | — | 25 % |

> **Note:** Madagascar IRSA is computed directly in the calculator (not via HRMS income tax slabs), so it appears in the `calculate_deductions` API output.

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Madagascar", gross, basic)` against live settings (CNaPS 1 %/13 %, Health 1 %/5 %, FMFP 1 %, ceiling MGA 2,101,440/year = MGA 175,120/month).

| Gross (MGA/month) | CNaPS Emp | CNaPS Empr | Health Emp | Health Empr | FMFP (empr) | IRSA |
|---|---|---|---|---|---|---|
| 400,000 | 4,000 | 52,000 | 4,000 | 20,000 | 4,000 | 2,299.95 |
| 700,000 | 7,000 | 91,000 | 7,000 | 35,000 | 7,000 | 46,099.50 |
| 1,200,000 | 12,000 | 156,000 | 12,000 | 60,000 | 12,000 | 173,898.95 |

*CNaPS and Health ceilings not reached at these gross levels (ceiling = MGA 175,120/month); FMFP has no ceiling and is applied to full gross.*

## Salary Structure

`setup_madagascar()` creates **Madagascar Payroll Template** (MGA):

- `IRSA` — computed by the Madagascar calculator
- `CNaPS Employee` — employee deduction
- `CNaPS Employer` — employer statistical component
- `Health Insurance Employee` — employee deduction
- `Health Insurance Employer` — employer statistical component
- `FMFP Training Fund` — employer levy

## Reports

- [Madagascar IRSA Remittance](../reports/madagascar-irsa-remittance.md)
- [Madagascar CNaPS Remittance](../reports/madagascar-cnapps-remittance.md)
