---
title: Malawi
order: 120
---

The Malawi module covers National Pension Scheme (NPS) contributions for employees and employers plus PAYE income tax, which is computed by the HRMS income-tax-slab engine using the **Malawi PAYE 2025** slab. Currency is **MWK** (Malawian Kwacha). The statutory authority is the Malawi Revenue Authority (MRA).

![Malawi Payroll Settings form](../images/malawi-settings-01-form.png)

## Settings

Navigate to **Malawi Payroll Settings** (`/app/malawi-payroll-settings`). The form has one settings record; save changes to update rates globally.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Date from which this rate set is effective. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Malawi**. |
| **Employee Rate** | `pension_employee_rate` | Percent | NPS employee contribution as % of gross pay. Default **5 %**. |
| **Employer Rate** | `pension_employer_rate` | Percent | NPS employer contribution as % of gross pay. Default **10 %**. |
| **PAYE Bands** | `paye_bands` | Table → Malawi PAYE Band | Reference bands (`from_amount`, `to_amount`, `rate`). These values are also loaded into the **Malawi PAYE 2025** Income Tax Slab used by HRMS; see [Salary Components and Structures](../reference/salary-components-and-structures.md). |

> **Note on band amounts:** The settings form description reads "monthly amounts in MWK" but the HRMS slab engine annualises gross pay before applying bands. Based on verified salary-slip calculations (see Example Calculations below), the numeric thresholds in the slab are treated as **annual** MWK values (e.g. the 150,000 threshold equals MWK 12,500/month).

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### National Pension Scheme (NPS)

Malawi's National Pension Scheme is administered under the Pension Act. Both employee and employer contribute a percentage of gross pay; there is no upper-income ceiling.

- **Employee contribution** (`Pension Employee MW`): `gross × pension_employee_rate / 100`
- **Employer contribution** (`Pension Employer MW`): `gross × pension_employer_rate / 100`

The employee component carries `exempted_from_income_tax = 1`, so HRMS deducts it from the employee's taxable gross before applying the PAYE slab.

### PAYE (Pay As You Earn)

PAYE is not computed inside the Malawi calculator. HRMS applies the **Malawi PAYE 2025** Income Tax Slab to annualised taxable income (gross minus the NPS employee deduction) and divides by 12 for the monthly amount. The salary component is `PAYE MW`.

**Annual PAYE bands (MWK):**

| From (MWK) | To (MWK) | Rate |
|---|---|---|
| 0 | 150,000 | 0 % |
| 150,001 | 500,000 | 25 % |
| 500,001 | 2,550,000 | 30 % |
| 2,550,001 | — | 35 % |

The annual tax-free threshold of MWK 150,000 equates to approximately MWK 12,500 per month.

## Example Calculations

Inputs and outputs verified via `payroll_africa.api.calculate_deductions("Malawi", gross, basic)` against the live settings (NPS employee 5 %, employer 10 %).

PAYE figures below are derived from the submitted salary slip for the sample company for Malawi (gross MWK 800,000; see salary-slip screenshots).

| Gross (MWK/month) | NPS Employee | NPS Employer | Monthly PAYE (HRMS slab) | Net (approx.) |
|---|---|---|---|---|
| 150,000 | 7,500 | 15,000 | 0 | 142,500 |
| 600,000 | 30,000 | 60,000 | — | — |
| 800,000 | 40,000 | 80,000 | 250,167 | 509,833 |
| 2,700,000 | 135,000 | 270,000 | — | — |

*PAYE for gross 800,000 verified from a submitted salary slip: annual taxable = (800,000 − 40,000) × 12 = MWK 9,120,000; slab gives MWK 3,002,000/year = MWK 250,167/month.*

![Malawi salary slip — Details tab](../images/malawi-salary-slip-01.png)

![Malawi salary slip — Earnings and Deductions tab](../images/malawi-salary-slip-02-earnings-deductions.png)

## Salary Structure

`setup_malawi()` creates the **Malawi Payroll Template** salary structure (currency MWK) containing:

- `PAYE MW` — income-tax-slab component (computed by HRMS)
- `Pension Employee MW` — employee deduction (`exempted_from_income_tax = 1`)
- `Pension Employer MW` — employer statistical component

## Reports

- [MRA P12 PAYE Return](../reports/mra-p12-paye-return.md) — monthly PAYE return for MRA
- [MRA P9 Deduction Certificate](../reports/mra-p9-deduction-certificate.md) — annual certificate per employee
