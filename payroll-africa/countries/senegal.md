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
| CSS Health Employee | Employee | Gross pay (capped) | ~3%, cap = `css_ceiling` | `css_employee_rate`, `css_ceiling` |
| CSS Health Employer | Employer | Gross pay (capped) | 7% (live), cap = `css_ceiling` | `css_employer_rate`, `css_ceiling` |
| AMO Health Employee | Employee | Gross pay (capped) | 3% (if `amo_applicable = 1`) | `amo_employee_rate`, `amo_ceiling` |
| AMO Health Employer | Employer | Gross pay (capped) | 3% (if `amo_applicable = 1`) | `amo_employer_rate`, `amo_ceiling` |
| Income Tax | Employee | Gross − IPRES − CSS − AMO (annual, with threshold) | Progressive 0–43% annual → ÷12 monthly | `income_tax_bands`, `tax_free_threshold_annual` |

**IPRES ceiling:** Stored directly in `ipres_ceiling` (live value: 432,000 XOF/month). A helper `_get_ipres_ceiling()` that derives the ceiling from `minimum_wage × ipres_ceiling_multiplier` exists in the code but is dead code — the compute methods use `ipres_ceiling` directly.

**AMO health:** Only computed when `amo_applicable = 1`. Disabled by default. AMO is legally required for companies with more than 20 employees.

**CSS employee rate:** The code hard-codes `css_employee_rate or 3`, so even if the database value is 0 the rate falls back to 3%. See [Edge cases](#edge-cases-and-known-limitations).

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
| IPRES Ceiling (XOF) | `ipres_ceiling` | Currency | 299,000 | 432,000 | Monthly gross ceiling for IPRES. |
| Monthly Minimum Wage (XOF) — SMIG | `minimum_wage` | Currency | 74,750 | 74,750 | Used for reference; `_get_ipres_ceiling()` derives a ceiling from this field but that helper is unused. |
| IPRES Ceiling Multiplier | `ipres_ceiling_multiplier` | Int | 4 | 6 | Multiplier for `_get_ipres_ceiling()` (dead code; does not affect actual ceiling). |
| CSS Health Employee Rate | `css_employee_rate` | Percent | 3 | 0 | CSS employee rate. Code default is 3% regardless (see edge cases). |
| CSS Health Employer Rate | `css_employer_rate` | Percent | 5 | 7 | CSS employer rate. Live site confirmed 7% from setup.py. |
| CSS Ceiling (XOF) | `css_ceiling` | Currency | 299,000 | 432,000 | Monthly gross ceiling for CSS. |
| **AMO Health Insurance** section | | | | | |
| AMO Health Applicable (>20 employees) | `amo_applicable` | Check | 0 | 0 | Tick to enable AMO for companies with more than 20 employees. |
| AMO Employee Rate | `amo_employee_rate` | Percent | 3 | 3 | AMO employee rate (applies only if `amo_applicable = 1`). |
| AMO Employer Rate | `amo_employer_rate` | Percent | 3 | 3 | AMO employer rate. |
| AMO Ceiling (XOF) | `amo_ceiling` | Currency | 299,000 | 250,000 | Monthly gross ceiling for AMO. |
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

Settings in force: `ipres_employee_rate=5.6`, `ipres_employer_rate=8.4`, `ipres_ceiling=432,000`, `css_employee_rate=3` (effective; see edge cases), `css_employer_rate=7`, `css_ceiling=432,000`, `amo_applicable=0`, `tax_free_threshold_annual=630,000`, `number_of_dependent_children=0`.

### Example 1 — XOF 100,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| IPRES Pension Employee | 5,600 (5.6% × 100,000) | Employee |
| CSS Health Employee | 3,000 (3% × 100,000) | Employee |
| Income Tax | 7,779.98 | Employee |
| IPRES Pension Employer | 8,400 (8.4%) | Employer |
| CSS Health Employer | 7,000 (7%) | Employer |
| **Employee total** | **16,379.98** | |
| **Net pay** | **83,620.02** | |

IR walk-through: Taxable = 100,000 − 5,600 − 3,000 = 91,400/month → annual 1,096,800.  
Annual IR: (1,096,800 − 630,000) = 466,800 in the 20% bracket → 93,360/year → **7,780/month**.

### Example 2 — XOF 300,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| IPRES Pension Employee | 16,800 | Employee |
| CSS Health Employee | 9,000 | Employee |
| Income Tax | 59,259.96 | Employee |
| IPRES Pension Employer | 25,200 | Employer |
| CSS Health Employer | 21,000 | Employer |
| **Employee total** | **85,059.96** | |
| **Net pay** | **214,940.04** | |

### Example 3 — XOF 800,000 gross (above IPRES/CSS ceiling)

IPRES and CSS ceiling = 432,000 XOF.

| Component | Amount (XOF) | Party |
|---|---|---|
| IPRES Pension Employee | 24,192 (5.6% × 432,000) | Employee |
| CSS Health Employee | 12,960 (3% × 432,000) | Employee |
| Income Tax | 229,253.66 | Employee |
| IPRES Pension Employer | 36,288 (8.4% × 432,000) | Employer |
| CSS Health Employer | 30,240 (7% × 432,000) | Employer |
| **Employee total** | **266,405.66** | |
| **Net pay** | **533,594.34** | |

## Salary structure and components created by setup

`setup_senegal()` (`setup.py:3758`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` |
|---|---|---|---|
| Income Tax | IR | Deduction | No |
| IPRES Pension Employee | IPRESe | Deduction | **Yes** |
| IPRES Pension Employer | IPRESr | Employer Contribution | No |
| CSS Health Employer | CSSr | Employer Contribution | No |
| AMO Health Employee | AMOe | Deduction | **Yes** |
| AMO Health Employer | AMOr | Employer Contribution | No |

> **Note:** "CSS Health Employee" is **not** created as a separate salary component by `setup_senegal()`. The CSS employee deduction is computed but posts to the existing `Income Tax` component or is absent from the structure list. Verify on the running site whether `CSS Health Employee` appears on salary slips.

**Salary structure:** "Senegal Payroll Template" (currency XOF).  
**Income Tax Slab:** "Senegal IR 2026" (currency XOF, `effective_from = 2026-01-01`) with annual bands.

## Reports

| Report | Slug |
|---|---|
| Senegal IR Return | [senegal-ir-return](../reports/senegal-ir-return.md) |
| Senegal IPRES Remittance | [senegal-ipres-remittance](../reports/senegal-ipres-remittance.md) |

## Edge cases and known limitations

1. **CSS employee rate always 3%** (`calculators/senegal.py:102`): The code uses `flt(self.settings.css_employee_rate or 3) / 100`. In Python, `0 or 3 = 3`, so if the stored value is 0 (which `setup_senegal()` sets), the effective rate is always 3%. `setup.py:3778` sets `doc.css_employee_rate = 0` intending to disable the CSS employee deduction, but the `or 3` fallback overrides it. The CSS employee deduction therefore always appears on every Senegal slip.

2. **`_get_ipres_ceiling()` is dead code** (`calculators/senegal.py:79–83`): This method derives a ceiling from `minimum_wage × ipres_ceiling_multiplier`, but neither `_compute_ipres_employee` nor `_compute_ipres_employer` call it — both use `self.settings.ipres_ceiling or 432000` directly. The multiplier field and minimum-wage-based ceiling calculation have no effect.

3. **DocType JSON defaults differ from `setup.py` values**: The DocType JSON `ipres_ceiling` default is 299,000, `ipres_ceiling_multiplier` is 4, `css_employee_rate` is 3%, `css_employer_rate` is 5%, and `css_ceiling` is 299,000. After `setup_senegal()` runs, the live record has 432,000 / 6 / 0 / 7% / 432,000 respectively.

4. **Duplicate docstring line** (`calculators/senegal.py:138`): Line 138 is a verbatim repeat of line 137 in the income tax docstring.

5. **`CSS Health Employee` component not in salary structure**: `_create_senegal_salary_components` does not create a `CSS Health Employee` salary component, but the calculator emits `CSS Health Employee` as a result key. This means the amount computed by the calculator cannot be mapped to a salary component on the slip unless the component is added manually.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Senegal IR Return report](../reports/senegal-ir-return.md)
- [Senegal IPRES Remittance report](../reports/senegal-ipres-remittance.md)
