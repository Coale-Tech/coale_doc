---
title: Angola
order: 150
---

The Angola module covers INSS (Instituto Nacional de Segurança Social) contributions for employees and employers. IRT (Imposto sobre o Rendimento do Trabalho — labour income tax) is computed by the HRMS income-tax-slab engine using the **Angola PAYE 2025** slab. Currency is **AOA** (Angolan Kwanza). Statutory authority: Administração Geral Tributária (AGT) for IRT, INSS for social security.

![Angola Payroll Settings form](../images/angola-settings-01-form.png)

## Settings

Navigate to **Angola Payroll Settings** (`/app/angola-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Angola**. |
| **INSS Employee Rate** | `inss_employee_rate` | Percent | INSS employee contribution (% of gross). **Current DB value: 3 %.** |
| **INSS Employer Rate** | `inss_employer_rate` | Percent | INSS employer contribution (% of gross). **Current DB value: 8 %.** See Known Issues. |
| **PAYE Bands** | `paye_bands` | Table → Angola PAYE Band | Reference monthly IRT bands. Loaded into the **Angola PAYE 2025** Income Tax Slab. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### INSS

INSS contributions apply to gross pay with no statutory ceiling.

- **Employee** (`INSS Employee AO`): `gross × inss_employee_rate / 100`
- **Employer** (`INSS Employer AO`): `gross × inss_employer_rate / 100`

The employee component carries `exempted_from_income_tax = 1`, so HRMS deducts it from the employee's gross before applying the IRT slab.

### IRT (Labour Income Tax)

IRT is not computed inside the Angola calculator. HRMS applies the **Angola PAYE 2025** Income Tax Slab to annualised taxable income (gross minus INSS employee) and divides by 12. The salary component is `PAYE AO`.

**Angola PAYE 2025 — monthly bands (AOA):**

The bands in the settings and slab represent monthly gross income thresholds:

| Monthly From (AOA) | Monthly To (AOA) | Rate |
|---|---|---|
| 0 | 100,000 | 0 % |
| 100,001 | 150,000 | 13 % |
| 150,001 | 200,000 | 16 % |
| 200,001 | 300,000 | 18 % |
| 300,001 | 500,000 | 19 % |
| 500,001 | 1,000,000 | 20 % |
| 1,000,001 | 1,500,000 | 21 % |
| 1,500,001 | 2,000,000 | 22 % |
| 2,000,001 | 2,500,000 | 23 % |
| 2,500,001 | 5,000,000 | 24 % |
| 5,000,001 | 10,000,000 | 24.5 % |
| 10,000,001 | — | 25 % |

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Angola", gross, basic)` against live settings (INSS employee 3 %, employer 8 %).

| Gross (AOA/month) | INSS Employee (3 %) | INSS Employer (8 %) |
|---|---|---|
| 80,000 | 2,400.00 | 6,400.00 |
| 200,000 | 6,000.00 | 16,000.00 |
| 800,000 | 24,000.00 | 64,000.00 |

*IRT is computed by HRMS separately and does not appear in `calculate_deductions` output.*

![Angola salary slip — Details tab](../images/angola-salary-slip-01.png)

![Angola salary slip — Earnings and Deductions tab](../images/angola-salary-slip-02-earnings-deductions.png)

## Salary Structure

`setup_angola()` creates **Angola Payroll Template** (AOA):

- `PAYE AO` — income-tax-slab component (computed by HRMS)
- `INSS Employee AO` — employee deduction (`exempted_from_income_tax = 1`)
- `INSS Employer AO` — employer statistical component

## Reports

- [INSS Angola Remittance](../reports/inss-angola-remittance.md)
- [AGT IRT Return](../reports/agt-irt-return.md)

## Known Issues

**INSS employer rate mismatch:** The DocType JSON default for `inss_employer_rate` is **8 %**, which is what the DB currently holds. `setup_angola()` (`setup.py` line ≈ 1653) attempts to set the employer rate to 15 % (the statutory rate per Decree 38/08), but the setup guard `if doc.paye_bands: return` fires because Angola's PAYE bands were already present from a prior initialisation, so the update is never applied. The effective employer rate in this installation is therefore **8 %** instead of the statutory 15 %. To correct, open **Angola Payroll Settings**, set **INSS Employer Rate** to **15**, and save.
