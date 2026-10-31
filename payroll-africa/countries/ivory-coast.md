---
title: Ivory Coast
order: 250
---

Ivory Coast (Côte d'Ivoire) is supported by the `IvoryCoastCalculator` using the CFA Franc (XOF). The calculator implements the ITS (Impôt sur les Traitements et Salaires) income tax, CNPS retirement contributions, family allowances, work-injury insurance, vocational training tax, and housing construction fund — all as defined by the DGI ordinance 2023-718 effective 1 January 2024. ITS applies a 20% standard deduction and XOF 5,500 family tax credits per half-share from the second bracket onward. The site has no Ivory Coast employees; worked examples use `calculate_deductions`.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| CNPS Retirement Employee | Employee | Gross pay (capped) | 6.3%, cap 3,375,000 XOF/month | `cnps_employee_rate`, `cnps_ceiling` |
| CNPS Retirement Employer | Employer | Gross pay (capped) | 7.7%, cap 3,375,000 XOF/month | `cnps_employer_rate`, `cnps_ceiling` |
| CNPS Family Allowances | Employer | Gross pay (uncapped) | 5.75% | `family_allowances_rate` |
| Work Injury Insurance | Employer | Gross pay (uncapped) | 2–5% by risk class | `work_injury_risk_class` |
| Vocational Training Tax | Employer | Gross pay (uncapped) | 1.2% | `training_tax_rate` |
| Housing Construction Fund | Employer | Gross pay (uncapped) | 1.5% | `housing_fund_rate` |
| ITS | Employee | Taxable income (gross × 80%) | Progressive 0–32% monthly; see bands below | `its_bands`, `standard_deduction_rate` |

**CNPS cap:** Both employee and employer contributions are capped at `cnps_ceiling` (default 3,375,000 XOF/month). Above this ceiling the rate applies only to the first 3,375,000 XOF.

**Work-injury risk class:** Class 1 (office/administrative) = 2%; Class 2 = 2.5%; Class 3 = 3%; Class 4 = 4%; Class 5 (hazardous) = 5%.

## Settings

**Ivory Coast Payroll Settings** (`ivory-coast-payroll-settings`) is a single-instance DocType. Open at `/app/ivory-coast-payroll-settings`.

![Ivory Coast Payroll Settings form](../images/ivory-coast-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Reference date. |
| Enabled | `enabled` | Check | 1 | Enables Ivory Coast deductions. |
| **CNPS Retirement** section | | | | |
| CNPS Employee Rate | `cnps_employee_rate` | Percent | 6.3 | Employee CNPS retirement contribution. |
| CNPS Employer Rate | `cnps_employer_rate` | Percent | 7.7 | Employer CNPS retirement contribution. |
| CNPS Ceiling | `cnps_ceiling` | Currency | 3,375,000 | Monthly gross pay cap for CNPS. |
| **Employer Contributions** section | | | | |
| Family Allowances Rate | `family_allowances_rate` | Percent | 5.75 | CNPS family allowances — employer only. |
| Training Tax Rate | `training_tax_rate` | Percent | 1.2 | Vocational training tax — employer only. |
| Housing Fund Rate | `housing_fund_rate` | Percent | 1.5 | Housing construction fund — employer only. |
| Work Injury Risk Class | `work_injury_risk_class` | Int | 1 | Risk class 1–5 mapping to 2%, 2.5%, 3%, 4%, 5%. |
| **ITS** section | | | | |
| Standard Deduction Rate | `standard_deduction_rate` | Percent | 20 | Automatic standard deduction applied to gross before ITS. |
| Family Shares | `family_shares` | Int | 1 | Number of half-shares for ITS tax credit (quotient familial). |
| Max Shares | `max_shares` | Int | 5 | Maximum half-shares allowed (statutory cap = 5). |
| Tax Credit per Share | `tax_credit_per_share` | Currency | 5,500 | XOF credit per half-share, applied once ITS exceeds the first bracket. |
| ITS Bands | `its_bands` | Table | — | Child table (`Ivory Coast PAYE Band`) with monthly ITS bands in XOF. |

### Seeded ITS band rows

| From (XOF/month) | To (XOF/month) | Rate |
|---|---|---|
| 0 | 150,000 | 0% |
| 150,001 | 300,000 | 12% |
| 300,001 | 500,000 | 18% |
| 500,001 | 1,000,000 | 25% |
| 1,000,001 | 2,000,000 | 30% |
| 2,000,001 | unlimited | 32% |

## How ITS is computed

`IvoryCoastCalculator._compute_its()` (`calculators/ivory_coast.py:115`):

1. **Standard deduction:** Taxable income = gross × (1 − `standard_deduction_rate`/100). Default: gross × 0.80.
2. **Progressive ITS:** Apply monthly bands to taxable income.
3. **Family tax credits:** If taxable income exceeds the second bracket lower bound (XOF 150,000), subtract `family_shares` × `tax_credit_per_share`. Cap shares at `max_shares` (5). Default credit = 1 × 5,500 = XOF 5,500.
4. Result floored at 0.

**Quotient familial / parts fiscales:** The `family_shares` field counts half-shares (parts). A single person with no children has 1 share. The credit is XOF 5,500 per half-share, up to 5 shares. The employee's individual `family_shares` is not read from the Employee record — it is a global default in the settings.

## Worked examples

Settings: `cnps_employee_rate=6.3`, `cnps_employer_rate=7.7`, `cnps_ceiling=3,375,000`, `family_allowances_rate=5.75`, `work_injury_risk_class=1` (2%), `training_tax_rate=1.2`, `housing_fund_rate=1.5`, `standard_deduction_rate=20`, `family_shares=1`.

### Example 1 — XOF 200,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNPS Retirement Employee | 12,600 (6.3%) | Employee |
| ITS | 0 | Employee |
| CNPS Retirement Employer | 15,400 (7.7%) | Employer |
| CNPS Family Allowances | 11,500 (5.75%) | Employer |
| Work Injury Insurance | 4,000 (2%) | Employer |
| Vocational Training Tax | 2,400 (1.2%) | Employer |
| Housing Construction Fund | 3,000 (1.5%) | Employer |
| **Employee total** | **12,600** | |
| **Net pay** | **187,400** | |

ITS = 0: Taxable = 200,000 × 80% = 160,000. Band: (160,000 − 150,000) × 12% = 1,200. Credit: 1 × 5,500 = 5,500. Net ITS = 1,200 − 5,500 = −4,300 → floored at 0.

### Example 2 — XOF 500,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNPS Retirement Employee | 31,500 | Employee |
| ITS | 30,499.70 | Employee |
| CNPS Retirement Employer | 38,500 | Employer |
| CNPS Family Allowances | 28,750 | Employer |
| Work Injury Insurance | 10,000 | Employer |
| Vocational Training Tax | 6,000 | Employer |
| Housing Construction Fund | 7,500 | Employer |
| **Employee total** | **61,999.70** | |
| **Net pay** | **438,000.30** | |

ITS walk-through: Taxable = 400,000. (300,000−150,000)×12% + (400,000−300,000)×18% = 18,000 + 18,000 = 36,000 − 5,500 credit = **30,500** ≈ 30,499.70.

### Example 3 — XOF 1,500,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNPS Retirement Employee | 94,500 | Employee |
| ITS | 233,499.15 | Employee |
| CNPS Retirement Employer | 115,500 | Employer |
| CNPS Family Allowances | 86,250 | Employer |
| Work Injury Insurance | 30,000 | Employer |
| Vocational Training Tax | 18,000 | Employer |
| Housing Construction Fund | 22,500 | Employer |
| **Employee total** | **327,999.15** | |
| **Net pay** | **1,172,000.85** | |

ITS walk-through: Taxable = 1,200,000. Bands: (300K−150K)×12% + (500K−300K)×18% + (1M−500K)×25% + (1.2M−1M)×30% = 18,000 + 36,000 + 125,000 + 60,000 = 239,000 − 5,500 = **233,500** ≈ 233,499.15.

## Salary structure and components created by setup

`setup_ivory_coast()` (`setup.py:2700`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` |
|---|---|---|---|
| ITS | ITS | Deduction | No |
| CNPS Retirement Employee | CNPSe | Deduction | **Yes** |
| CNPS Retirement Employer | CNPSr | Employer Contribution | No |
| CNPS Family Allowances | FA | Employer Contribution | No |
| Work Injury Insurance | WII | Employer Contribution | No |
| Vocational Training Tax | VTT | Employer Contribution | No |
| Housing Construction Fund | HCF | Employer Contribution | No |

**Salary structure:** "Ivory Coast Payroll Template" (currency XOF).  
**Income Tax Slab:** "Ivory Coast ITS 2025" (currency XOF) with the same monthly bands. ITS is computed directly by the calculator; the slab is informational.

## Reports

| Report | Slug |
|---|---|
| Ivory Coast CNPS Remittance | [ivory-coast-cnps-remittance](../reports/ivory-coast-cnps-remittance.md) |
| Ivory Coast ITS Remittance | [ivory-coast-its-remittance](../reports/ivory-coast-its-remittance.md) |

## Edge cases and known limitations

1. **Global family shares**: `family_shares` is a single setting applied to all employees. There is no per-employee half-share field. To handle employees with different family situations, set `family_shares` to the most common value and adjust net pay manually, or extend the integration with a per-employee custom field.

2. **Work injury applies to full gross (no cap)**: Unlike CNPS, the work-injury rate applies to uncapped gross. This matches the CNPS/DGI rules but means cost-to-company grows linearly without bound.

3. **ITS computed in calculator AND as HRMS slab**: Similar to Ghana, the `ITS` salary component has `variable_based_on_taxable_salary = 1` and an Income Tax Slab "Ivory Coast ITS 2025" exists. The calculator also computes ITS independently. Monitor for double-count on slips where both code paths trigger.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Ivory Coast CNPS Remittance report](../reports/ivory-coast-cnps-remittance.md)
- [Ivory Coast ITS Remittance report](../reports/ivory-coast-its-remittance.md)
