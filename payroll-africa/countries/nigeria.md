---
title: Nigeria
order: 390
---

Nigeria is supported by the `NigeriaCalculator` using the Nigerian Naira (NGN). The calculator computes Contributory Pension, NHF, NHIS, NSITF, and ITF contributions. Personal Income Tax (PAYE) is not computed by the regional calculator — HRMS handles it through an Income Tax Slab named **Nigeria PAYE 2025** that is seeded at setup. The site holds five submitted March 2026 salary slips for the sample Nigeria company.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| Pension Employee NG | Employee | Gross pay | 8% (configurable) | `pension_employee_rate` |
| Pension Employer NG | Employer | Gross pay | 10% (configurable) | `pension_employer_rate` |
| NHF NG | Employee | Gross pay | 2.5% (configurable) | `nhf_rate` |
| NHIS Employee NG | Employee | Gross pay | 5% (configurable) | `nhis_employee_rate` |
| NHIS Employer NG | Employer | Gross pay | 10% (configurable) | `nhis_employer_rate` |
| NSITF NG | Employer | Gross pay | 1% (configurable) | `nsitf_rate` |
| ITF NG | Employer | Gross pay | 1% (configurable) | `itf_rate` |
| PAYE NG | Employee | Taxable income (gross minus pre-tax deductions) | Progressive 7–24% — see Income Tax Slab | HRMS Income Tax Slab |

**Pre-tax deductions:** `Pension Employee NG` and `NHF NG` are created with `exempted_from_income_tax = 1`, which reduces the taxable base HRMS presents to the Income Tax Slab.

## Settings

**Nigeria Payroll Settings** (`nigeria-payroll-settings`) is a single-instance DocType. Open it at **Payroll Africa → Nigeria Payroll Settings** or `/app/nigeria-payroll-settings`.

![Nigeria Payroll Settings form](../images/nigeria-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Date from which these rates apply. For reference only; not enforced by the calculator. |
| Enabled | `enabled` | Check | 1 | Must be ticked for deductions to be applied. |
| **Pension (CPS)** section | | | | |
| Employee Rate | `pension_employee_rate` | Percent | 8 | Employee contribution (% of gross). Minimum 8% per PenCom regulations. |
| Employer Rate | `pension_employer_rate` | Percent | 10 | Employer contribution (% of gross). Minimum 10% per PenCom regulations. |
| **NHF** section | | | | |
| NHF Rate | `nhf_rate` | Percent | 2.5 | National Housing Fund — employee only (% of gross). Fixed by statute. |
| **NHIS** section | | | | |
| Employee Rate | `nhis_employee_rate` | Percent | 5 | NHIS employee contribution (% of gross). |
| Employer Rate | `nhis_employer_rate` | Percent | 10 | NHIS employer contribution (% of gross). |
| **NSITF** section | | | | |
| NSITF Rate | `nsitf_rate` | Percent | 1 | Nigeria Social Insurance Trust Fund — employer only (% of gross). |
| **ITF** section | | | | |
| ITF Rate | `itf_rate` | Percent | 1 | Industrial Training Fund — employer only (% of gross). |
| **PAYE** section | | | | |
| PAYE Bands | `paye_bands` | Table | — | Child table (`Nigeria PAYE Band`) holding progressive monthly tax bands. Seeded rows below. |

### Seeded PAYE band rows

The `setup_nigeria()` function seeds these bands into **Nigeria Payroll Settings** and also into the HRMS **Income Tax Slab** named "Nigeria PAYE 2025".

| From (NGN) | To (NGN) | Rate |
|---|---|---|
| 0 | 25,000 | 7% |
| 25,001 | 50,000 | 11% |
| 50,001 | 91,667 | 15% |
| 91,668 | 133,333 | 19% |
| 133,334 | 266,667 | 21% |
| 266,668 | unlimited | 24% |

> **Edge case:** These band amounts are monthly FIRS thresholds (FIRS annual amounts ÷ 12). Because HRMS applies the Income Tax Slab to *annual* projected income (monthly taxable × 12), almost all income above NGN 266,667/month (NGN 3.2 M/year) falls into the top 24% band. The actual FIRS annual thresholds (300 K, 600 K, 1.1 M, 1.6 M, 3.2 M NGN/year) should be entered into the HRMS Income Tax Slab instead. See [Edge cases and known limitations](#edge-cases-and-known-limitations).

## How PAYE is computed

PAYE is **not** computed by the regional calculator (`NigeriaCalculator.compute()` explicitly skips it). HRMS computes it from the Income Tax Slab:

1. HRMS sums all earnings to get gross pay.
2. Components marked `exempted_from_income_tax = 1` (Pension Employee NG, NHF NG) reduce the taxable base.
3. HRMS multiplies the monthly taxable base by 12 to project annual income.
4. The Income Tax Slab **Nigeria PAYE 2025** is applied to the annual figure.
5. The annual tax is divided by 12 and posted as `PAYE NG`.

The regional calculator then adds its non-PAYE deductions (Pension, NHF, NHIS, NSITF, ITF) to the salary slip after HRMS finishes its slab computation.

## Worked examples

Settings in force: Pension 8%/10%, NHF 2.5%, NHIS 5%/10%, NSITF 1%, ITF 1%.  
PAYE is excluded from `calculate_deductions` results (HRMS-computed). Values below are from live `calculate_deductions` calls.

### Example 1 — NGN 150,000 gross

| Component | Amount (NGN) | Party |
|---|---|---|
| Pension Employee NG | 12,000 | Employee |
| NHF NG | 3,750 | Employee |
| NHIS Employee NG | 7,500 | Employee |
| Pension Employer NG | 15,000 | Employer |
| NHIS Employer NG | 15,000 | Employer |
| NSITF NG | 1,500 | Employer |
| ITF NG | 1,500 | Employer |
| **Employee total (excl. PAYE)** | **23,250** | |
| **Net pay (excl. PAYE)** | **126,750** | |

### Example 2 — NGN 350,000 gross

| Component | Amount (NGN) | Party |
|---|---|---|
| Pension Employee NG | 28,000 | Employee |
| NHF NG | 8,750 | Employee |
| NHIS Employee NG | 17,500 | Employee |
| Pension Employer NG | 35,000 | Employer |
| NHIS Employer NG | 35,000 | Employer |
| NSITF NG | 3,500 | Employer |
| ITF NG | 3,500 | Employer |
| **Employee total (excl. PAYE)** | **54,250** | |
| **Net pay (excl. PAYE)** | **295,750** | |

### Example 3 — NGN 700,000 gross

| Component | Amount (NGN) | Party |
|---|---|---|
| Pension Employee NG | 56,000 | Employee |
| NHF NG | 17,500 | Employee |
| NHIS Employee NG | 35,000 | Employee |
| Pension Employer NG | 70,000 | Employer |
| NHIS Employer NG | 70,000 | Employer |
| NSITF NG | 7,000 | Employer |
| ITF NG | 7,000 | Employer |
| **Employee total (excl. PAYE)** | **108,500** | |
| **Net pay (excl. PAYE)** | **591,500** | |

### Live salary slip — Emeka Nwosu (NGN 500,000 gross)

This slip is from the sample Nigeria company, March 2026 payroll.

![Submitted Nigeria salary slip for Emeka Nwosu](../images/nigeria-02-salary-slip.png)

| Component | Amount (NGN) |
|---|---|
| Gross pay | 500,000 |
| Pension Employee NG | 40,000 (8%) |
| NHF NG | 12,500 (2.5%) |
| NHIS Employee NG | 25,000 (5%) |
| PAYE NG (HRMS slab) | 105,955.56 |
| **Net pay** | **316,544.44** |
| Pension Employer NG | 50,000 (10%) |
| NHIS Employer NG | 50,000 (10%) |
| NSITF NG | 5,000 (1%) |
| ITF NG | 5,000 (1%) |

**PAYE walk-through (Income Tax Slab applied to annual income):**  
Pre-tax deductions = Pension 40,000 + NHF 12,500 = 52,500.  
Taxable monthly = 500,000 − 52,500 = 447,500.  
Annual projected = 447,500 × 12 = 5,370,000.  
Applied to bands (treated as annual by HRMS): annual tax = 1,271,466.  
Monthly PAYE = 1,271,466 ÷ 12 ≈ **105,955.56** ✓

## Salary structure and components created by setup

`setup_nigeria()` (`setup.py:1399`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` | `variable_based_on_taxable_salary` |
|---|---|---|---|---|
| PAYE NG | PAYENG | Deduction | No | **Yes** (HRMS computes from slab) |
| Pension Employee NG | PENSeNG | Deduction | **Yes** | No |
| Pension Employer NG | PENSrNG | Employer Contribution | No | No |
| NHF NG | NHFNG | Deduction | **Yes** | No |
| NHIS Employee NG | NHISeNG | Deduction | No | No |
| NHIS Employer NG | NHISrNG | Employer Contribution | No | No |
| NSITF NG | NSITFNG | Employer Contribution | No | No |
| ITF NG | ITFNG | Employer Contribution | No | No |

**Salary structure:** "Nigeria Payroll Template" (currency NGN) with all eight components above.  
**Income Tax Slab:** "Nigeria PAYE 2025" (currency NGN) with the same monthly bands as the `paye_bands` child table.

## Reports

| Report | Slug |
|---|---|
| Nigeria PAYE Schedule | [nigeria-paye-schedule](../reports/nigeria-paye-schedule.md) |

## Edge cases and known limitations

1. **PAYE band scale mismatch** (`setup.py:1536–1541`, `calculators/nigeria.py:41`): The Nigeria PAYE Income Tax Slab bands use monthly FIRS amounts (e.g., 25,000 NGN) as thresholds. HRMS applies them as *annual* thresholds, so most income falls into the top 24% bracket far too early. The correct FIRS annual thresholds are 300,000 / 600,000 / 1,100,000 / 1,600,000 / 3,200,000 NGN. To fix, replace the "Nigeria PAYE 2025" Income Tax Slab bands with the FIRS annual amounts. The `paye_bands` child table on the settings form does not feed the HRMS slab; it is a separate record used only by the calculator (which skips PAYE for Nigeria).

2. **PAYE not in `calculate_deductions`**: The `calculate_deductions` API and worked examples above do not include PAYE because the NigeriaCalculator deliberately does not compute it. PAYE appears only on a real Salary Slip (see the live slip example above).

3. **No cap on pension or NHF**: The calculator applies rates to uncapped gross pay. PenCom allows a cap at a company's defined compensation ceiling; there is no ceiling field in Nigeria Payroll Settings.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Nigeria PAYE Schedule report](../reports/nigeria-paye-schedule.md)
