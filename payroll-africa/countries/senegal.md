---
title: Senegal
order: 420
---

Senegal is supported by the `SenegalCalculator` using the CFA Franc (XOF). The calculator computes IPRES pension contributions, CSS health insurance, optional AMO health insurance, and progressive income tax (IR). All are defined by IPRES, CSS, and DGI regulations as of 2025–2026. The site has no Senegal employees; worked examples use `calculate_deductions`.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| IPRES Pension Employee | Employee | Gross pay (capped) | 5.6%, cap = `ipres_ceiling` | `ipres_employee_rate`, `ipres_ceiling` |
| IPRES Pension Employer | Employer | Gross pay (capped) | 8.4%, cap = `ipres_ceiling` | `ipres_employer_rate`, `ipres_ceiling` |
| CSS Health Employee | Employee | Gross pay (capped) | 0% default (configurable), cap = `css_ceiling` | `css_employee_rate`, `css_ceiling` |
| CSS Health Employer | Employer | Gross pay (capped) | 7% (live), cap = `css_ceiling` | `css_employer_rate`, `css_ceiling` |
| AMO Health Employee | Employee | Gross pay (capped) | 3% (if `amo_applicable = 1`) | `amo_employee_rate`, `amo_ceiling` |
| AMO Health Employer | Employer | Gross pay (capped) | 3% (if `amo_applicable = 1`) | `amo_employer_rate`, `amo_ceiling` |
| Income Tax | Employee | Gross − IPRES − CSS − AMO (annual, with threshold) | Progressive 0–43% annual → ÷12 monthly | `income_tax_bands`, `tax_free_threshold_annual` |

**IPRES ceiling:** Stored directly in `ipres_ceiling` (default 432,000 XOF/month). The `minimum_wage` and `ipres_ceiling_multiplier` fields are reference only; both compute methods use `self.settings.ipres_ceiling` directly.

**AMO health:** Only computed when `amo_applicable = 1`. Disabled by default. AMO is legally required for companies with more than 20 employees.

**CSS employee rate:** 0% by default. If the field is `None` (blank in the database), the code falls back to 3%. Set to 0 to disable the CSS employee deduction — when the computed amount is zero the `CSS Health Employee` component is omitted from the result.

## Settings

**Senegal Payroll Settings** (`senegal-payroll-settings`) is a single-instance DocType. Open at `/app/senegal-payroll-settings`.

![Senegal Payroll Settings form](../images/senegal-01-settings.png)

| Field label | Fieldname | Type | DocType default | Live value (setup.py) | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | Reference date. |
| Enabled | `enabled` | Check | 1 | 1 | Enables Senegal deductions. |
| **IPRES Pension** section | | | | | |
| IPRES Employee Rate | `ipres_employee_rate` | Percent | 5.6 | 5.6 | Employee IPRES contribution on capped gross. |
| IPRES Employer Rate | `ipres_employer_rate` | Percent | 8.4 | 8.4 | Employer IPRES contribution on capped gross. |
| IPRES Ceiling (XOF) | `ipres_ceiling` | Currency | 432,000 | 432,000 | Monthly gross ceiling for IPRES. |
| Monthly Minimum Wage (XOF) — SMIG | `minimum_wage` | Currency | 74,750 | 74,750 | Reference only; does not affect the IPRES ceiling calculation. |
| IPRES Ceiling Multiplier | `ipres_ceiling_multiplier` | Int | 6 | 6 | Reference only; does not affect the ceiling calculation. |
| CSS Health Employee Rate | `css_employee_rate` | Percent | 0 | 0 | CSS employee rate. 0% disables the CSS employee deduction. If left blank (None), falls back to 3%. |
| CSS Health Employer Rate | `css_employer_rate` | Percent | 7 | 7 | CSS employer rate. |
| CSS Ceiling (XOF) | `css_ceiling` | Currency | 432,000 | 432,000 | Monthly gross ceiling for CSS. |
| **AMO Health Insurance** section | | | | | |
| AMO Health Applicable (>20 employees) | `amo_applicable` | Check | 0 | 0 | Tick to enable AMO for companies with more than 20 employees. |
| AMO Employee Rate | `amo_employee_rate` | Percent | 3 | 3 | AMO employee rate (applies only if `amo_applicable = 1`). |
| AMO Employer Rate | `amo_employer_rate` | Percent | 3 | 3 | AMO employer rate. |
| AMO Ceiling (XOF) | `amo_ceiling` | Currency | 250,000 | 250,000 | Monthly gross ceiling for AMO (CLEISS 2026). |
| **Income Tax** section | | | | | |
| Annual Tax-Free Threshold (XOF) | `tax_free_threshold_annual` | Currency | 630,000 | 630,000 | Annual income below which IR is zero. |
| Dependent Children | `number_of_dependent_children` | Int | 0 | 0 | Number of dependent children for tax deduction. |
| Deduction per Child (XOF) | `child_deduction` | Currency | 100,000 | 100,000 | Annual tax reduction per dependent child. |
| Maximum Deductible Children | `max_deductible_children` | Int | 6 | 6 | Cap on deductible children. |
| Senegal Tax Bands | `income_tax_bands` | Table | — | — | Child table (`Senegal Income Tax Band`) with annual IR bands in XOF. |

### Seeded income-tax band rows

| From (XOF/year) | To (XOF/year) | Rate |
|---|---|---|
| 0 | 630,000 | 0% |
| 630,001 | 1,500,000 | 20% |
| 1,500,001 | 4,000,000 | 30% |
| 4,000,001 | 8,000,000 | 35% |
| 8,000,001 | 13,500,000 | 37% |
| 13,500,001 | 50,000,000 | 40% |
| 50,000,001 | unlimited | 43% |

## How income tax (IR) is computed

`SenegalCalculator._compute_income_tax()` (`calculators/senegal.py:131`):

1. **Taxable income:** Monthly gross − IPRES employee − CSS employee − AMO employee (if applicable).
2. **Annualise:** Annual income = monthly taxable × 12.
3. **Threshold check:** If annual income ≤ `tax_free_threshold_annual` (630,000), return 0.
4. **Progressive bands:** Apply annual bands from `income_tax_bands` or hard-coded fallback.
5. **Family deductions:** Subtract `min(number_of_dependent_children, max_deductible_children)` × `child_deduction` from annual tax. Result floored at 0.
6. **Monthly IR:** Annual tax ÷ 12.

## Worked examples

Settings in force: `ipres_employee_rate=5.6`, `ipres_employer_rate=8.4`, `ipres_ceiling=432,000`, `css_employee_rate=0`, `css_employer_rate=7`, `css_ceiling=432,000`, `amo_applicable=0`, `tax_free_threshold_annual=630,000`, `number_of_dependent_children=0`.

### Example 1 — XOF 100,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| IPRES Pension Employee | 5,600 (5.6% × 100,000) | Employee |
| Income Tax | 8,380 | Employee |
| IPRES Pension Employer | 8,400 (8.4%) | Employer |
| CSS Health Employer | 7,000 (7%) | Employer |
| **Employee total** | **13,980** | |
| **Net pay** | **86,020** | |

IR walk-through: Taxable = 100,000 − 5,600 = 94,400/month → annual 1,132,800.  
Annual IR: (1,132,800 − 630,000) = 502,800 in the 20% bracket → 100,560/year → **8,380/month**.

### Example 2 — XOF 300,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| IPRES Pension Employee | 16,800 (5.6%) | Employee |
| Income Tax | 61,960 | Employee |
| IPRES Pension Employer | 25,200 (8.4%) | Employer |
| CSS Health Employer | 21,000 (7%) | Employer |
| **Employee total** | **78,760** | |
| **Net pay** | **221,240** | |

IR walk-through: Taxable = 300,000 − 16,800 = 283,200/month → annual 3,398,400.  
Annual IR: 870,000 × 20% + (3,398,400 − 1,500,000) × 30% = 174,000 + 569,520 = 743,520/year → **61,960/month**.

### Example 3 — XOF 800,000 gross (above IPRES/CSS ceiling)

IPRES and CSS ceiling = 432,000 XOF.

| Component | Amount (XOF) | Party |
|---|---|---|
| IPRES Pension Employee | 24,192 (5.6% × 432,000) | Employee |
| Income Tax | 234,048.96 | Employee |
| IPRES Pension Employer | 36,288 (8.4% × 432,000) | Employer |
| CSS Health Employer | 30,240 (7% × 432,000) | Employer |
| **Employee total** | **258,240.96** | |
| **Net pay** | **541,759.04** | |

IR walk-through: Taxable = 800,000 − 24,192 = 775,808/month → annual 9,309,696.  
Annual IR: 870,000 × 20% + 2,500,000 × 30% + 4,000,000 × 35% + 1,309,696 × 37% = 174,000 + 750,000 + 1,400,000 + 484,587.52 = 2,808,587.52/year → **234,048.96/month**.

## Salary structure and components created by setup

`setup_senegal()` (`setup.py:3758`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` |
|---|---|---|---|
| Income Tax | IR | Deduction | No |
| IPRES Pension Employee | IPRESe | Deduction | **Yes** |
| IPRES Pension Employer | IPRESr | Employer Contribution | No |
| CSS Health Employee | CSSe | Deduction | **Yes** |
| CSS Health Employer | CSSr | Employer Contribution | No |
| AMO Health Employee | AMOe | Deduction | **Yes** |
| AMO Health Employer | AMOr | Employer Contribution | No |

> **Note:** `CSS Health Employee` (CSSe) is only posted on slips where `css_employee_rate > 0`. With the default rate of 0%, the component is omitted from the result and does not appear on the slip.

**Salary structure:** "Senegal Payroll Template" (currency XOF).  
**Income Tax Slab:** "Senegal IR 2026" (currency XOF, `effective_from = 2026-01-01`) with annual bands.

## Reports

| Report | Slug |
|---|---|
| Senegal IR Return | [senegal-ir-return](../reports/senegal-ir-return.md) |
| Senegal IPRES Remittance | [senegal-ipres-remittance](../reports/senegal-ipres-remittance.md) |

## Edge cases and known limitations

> **Unverified:** The statutory ceiling for CSS (`css_ceiling`) is uncertain. CLEISS 2026 lists 250,000 XOF/month for health (AMO) and 80,000/month for family contributions, while older sources cite 432,000 for both. The current `css_ceiling` default of 432,000 (and the code fallback) reflects one source; verify against the current IPRES/CSS bulletin before relying on it for companies above the AMO threshold.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Senegal IR Return report](../reports/senegal-ir-return.md)
- [Senegal IPRES Remittance report](../reports/senegal-ipres-remittance.md)
