---
title: Mozambique
order: 360
---

The Mozambique module covers INSS (Instituto Nacional de Segurança Social) contributions for employees and employers. IRPS (Imposto sobre o Rendimento das Pessoas Singulares — personal income tax) is computed by the HRMS income-tax-slab engine using the **Mozambique PAYE 2025** slab. Currency is **MZN** (Mozambican Metical). Statutory authority: Autoridade Tributária de Moçambique (AT) for IRPS, INSS for social security.

![Mozambique Payroll Settings form](../images/mozambique-settings-01-form.png)

## Settings

Navigate to **Mozambique Payroll Settings** (`/app/mozambique-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Mozambique**. |
| **INSS Employee Rate** | `inss_employee_rate` | Percent | INSS employee contribution (% of gross). Default **3 %**. |
| **INSS Employer Rate** | `inss_employer_rate` | Percent | INSS employer contribution (% of gross). Default **4 %**. |
| **PAYE Bands** | `paye_bands` | Table → Mozambique PAYE Band | Reference monthly IRPS bands. Loaded into the **Mozambique PAYE 2025** Income Tax Slab. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### INSS

INSS contributions apply to gross pay with no statutory ceiling.

- **Employee** (`INSS Employee MZ`): `gross × inss_employee_rate / 100`
- **Employer** (`INSS Employer MZ`): `gross × inss_employer_rate / 100`

The employee component carries `exempted_from_income_tax = 1`, so HRMS deducts it from the employee's gross before applying the IRPS slab.

### IRPS (Personal Income Tax)

IRPS is not computed inside the Mozambique calculator. HRMS applies the **Mozambique PAYE 2025** Income Tax Slab to annualised taxable income (gross minus INSS employee) and divides by 12. The salary component is `PAYE MZ`.

**Mozambique PAYE 2025 — annual bands (MZN):**

The slab is created from the monthly reference bands below, which the HRMS engine applies to annualised income.

| Monthly From (MZN) | Monthly To (MZN) | Rate |
|---|---|---|
| 0 | 3,500 | 10 % |
| 3,501 | 14,000 | 15 % |
| 14,001 | 42,000 | 20 % |
| 42,001 | 126,000 | 25 % |
| 126,001 | — | 32 % |

> **Note:** The first band starts at MZN 0 with a 10 % rate (there is no zero-rate band). INSS employee pre-deduction lowers the effective IRPS base.

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Mozambique", gross, basic)` against live settings (INSS employee 3 %, employer 4 %).

| Gross (MZN/month) | INSS Employee (3 %) | INSS Employer (4 %) |
|---|---|---|
| 3,000 | 90.00 | 120.00 |
| 15,000 | 450.00 | 600.00 |
| 60,000 | 1,800.00 | 2,400.00 |

*IRPS is computed by HRMS separately and does not appear in `calculate_deductions` output.*

![Mozambique salary slip — Details tab](../images/mozambique-salary-slip-01.png)

![Mozambique salary slip — Earnings and Deductions tab](../images/mozambique-salary-slip-02-earnings-deductions.png)

## Salary Structure

`setup_mozambique()` creates **Mozambique Payroll Template** (MZN):

- `PAYE MZ` — income-tax-slab component (computed by HRMS)
- `INSS Employee MZ` — employee deduction (`exempted_from_income_tax = 1`)
- `INSS Employer MZ` — employer statistical component

## Reports

- [INSS Mozambique Remittance](../reports/inss-mozambique-remittance.md)
- [AT IRPS Return](../reports/at-irps-return.md)
