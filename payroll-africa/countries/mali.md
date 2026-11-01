---
title: Mali
order: 320
---

Mali is supported by the `MaliCalculator` using the CFA Franc (XOF). The calculator computes INSS (Institut National de Sécurité Sociale) pension contributions, AMO (Assurance Maladie Obligatoire) health contributions, and the ITS (Impôt sur les Traitements et Salaires) progressive income tax using monthly bands. The site has no Mali employees; worked examples use `calculate_deductions`.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| INSS Pension Employee | Employee | Gross pay (uncapped) | 3.6% (configurable) | `inss_employee_rate` |
| INSS Pension Employer | Employer | Gross pay (uncapped) | 5.4% (configurable) | `inss_employer_rate` |
| AMO Health Employee | Employee | Gross pay (uncapped) | 2% (configurable) | `amo_employee_rate` |
| AMO Health Employer | Employer | Gross pay (uncapped) | 3.5% (configurable) | `amo_employer_rate` |
| PIT | Employee | Gross − INSS employee − AMO employee | Progressive 0–40% monthly bands | `pit_bands`, `pit_threshold` |

**Contribution base:** `_get_contribution_base()` returns gross pay unconditionally — there is no ceiling field in Mali Payroll Settings and no cap is applied.

**PIT threshold:** XOF 175,000/month. Income at or below this amount is tax-free.

## Settings

**Mali Payroll Settings** (`mali-payroll-settings`) is a single-instance DocType. Open at `/app/mali-payroll-settings`.

![Mali Payroll Settings form](../images/mali-01-settings.png)

| Field label | Fieldname | Type | DocType default | Live value (setup.py) | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | Reference date. |
| Enabled | `enabled` | Check | 1 | 1 | Enables Mali deductions. |
| **INSS Pension** section | | | | | |
| INSS Employee Rate | `inss_employee_rate` | Percent | 3.6 | 3.6 | Employee INSS pension contribution. |
| INSS Employer Rate | `inss_employer_rate` | Percent | 5.4 | 5.4 | Employer INSS pension contribution. |
| Monthly Minimum Wage (XOF) | `minimum_wage` | Currency | 75,000 | 75,000 | Reference minimum wage. Not used in contribution calculation. |
| AMO Health Employee Rate | `amo_employee_rate` | Percent | 2 | 2 | Employee AMO contribution. |
| AMO Health Employer Rate | `amo_employer_rate` | Percent | 3.5 | 3.5 | Employer AMO contribution. |
| **PIT** section | | | | | |
| PIT Tax-Free Threshold (XOF Monthly) | `pit_threshold` | Currency | 175,000 | 175,000 | Monthly PIT-free threshold. Income at or below this is tax-free. |
| **Mali Tax Bands** section | | | | | |
| Mali Tax Bands | `pit_bands` | Table | — | — | Child table (`Mali PIT Band`) with monthly ITS bands in XOF. |

### Seeded PIT band rows

These are **monthly** XOF thresholds applied directly to monthly taxable income.

| From (XOF/month) | To (XOF/month) | Rate |
|---|---|---|
| 0 | 175,000 | 0% |
| 175,001 | 600,000 | 5% |
| 600,001 | 1,200,000 | 13% |
| 1,200,001 | 1,800,000 | 20% |
| 1,800,001 | 2,400,000 | 28% |
| 2,400,001 | 3,500,000 | 34% |
| 3,500,001 | unlimited | 40% |

## How PIT (ITS) is computed

`MaliCalculator._compute_pit()` (`calculators/mali.py:86`):

1. Taxable income = gross − INSS employee − AMO employee.
2. If taxable income ≤ `pit_threshold` (175,000), return 0.
3. Apply monthly bands directly (no annualisation).
4. If `pit_bands` in settings is populated, use those rows; otherwise apply the hard-coded bands.

## Worked examples

Settings: `inss_employee_rate=3.6`, `inss_employer_rate=5.4`, `amo_employee_rate=2`, `amo_employer_rate=3.5`, `pit_threshold=175,000`.

### Example 1 — XOF 150,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| INSS Pension Employee | 5,400 (3.6%) | Employee |
| AMO Health Employee | 3,000 (2%) | Employee |
| PIT | 0 (taxable 141,600 ≤ 175,000) | Employee |
| INSS Pension Employer | 8,100 (5.4%) | Employer |
| AMO Health Employer | 5,250 (3.5%) | Employer |
| **Employee total** | **8,400** | |
| **Net pay** | **141,600** | |

### Example 2 — XOF 400,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| INSS Pension Employee | 14,400 (3.6%) | Employee |
| AMO Health Employee | 8,000 (2%) | Employee |
| PIT | 10,129.95 | Employee |
| INSS Pension Employer | 21,600 (5.4%) | Employer |
| AMO Health Employer | 14,000 (3.5%) | Employer |
| **Employee total** | **32,529.95** | |
| **Net pay** | **367,470.05** | |

PIT: Taxable = 400,000 − 14,400 − 8,000 = 377,600. (377,600 − 175,000) = 202,600 in the 5% band → 202,600 × 5% = **10,130**.

### Example 3 — XOF 1,000,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| INSS Pension Employee | 36,000 (3.6%) | Employee |
| AMO Health Employee | 20,000 (2%) | Employee |
| PIT | 65,969.82 | Employee |
| INSS Pension Employer | 54,000 (5.4%) | Employer |
| AMO Health Employer | 35,000 (3.5%) | Employer |
| **Employee total** | **121,969.82** | |
| **Net pay** | **878,030.18** | |

PIT: Taxable = 944,000. (600,000 − 175,000) × 5% + (944,000 − 600,000) × 13% = 21,250 + 44,720 = **65,970**.

## Salary structure and components created by setup

`setup_mali()` (`setup.py:3829`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` |
|---|---|---|---|
| PIT | ITS | Deduction | No |
| INSS Pension Employee | INPSe | Deduction | **Yes** |
| INSS Pension Employer | INPSr | Employer Contribution | No |
| AMO Health Employee | AMOe | Deduction | **Yes** |
| AMO Health Employer | AMOr | Employer Contribution | No |

**Salary structure:** "Mali Payroll Template" (currency XOF).  
**Income Tax Slab:** "Mali ITS 2025" (currency XOF) with the same monthly bands.

## Reports

| Report | Slug |
|---|---|
| Mali PIT Return | [mali-pit-return](../reports/mali-pit-return.md) |
| Mali INSS Remittance | [mali-inss-remittance](../reports/mali-inss-remittance.md) |

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Mali PIT Return report](../reports/mali-pit-return.md)
- [Mali INSS Remittance report](../reports/mali-inss-remittance.md)
