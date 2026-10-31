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

**Contribution base:** `_get_contribution_base()` returns gross pay unconditionally (no ceiling). The module docstring's claim of "capped at XOF 8× minimum wage" is incorrect — the code does not cap. See [Edge cases](#edge-cases-and-known-limitations).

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
| INSS Employer Rate | `inss_employer_rate` | Percent | 8.4 | 5.4 | Employer INSS pension contribution. Live value 5.4% (see edge cases). |
| Monthly Minimum Wage (XOF) | `minimum_wage` | Currency | 75,000 | 75,000 | Reference minimum wage. Not used in contribution ceiling calculation. |
| AMO Health Employee Rate | `amo_employee_rate` | Percent | 3 | 2 | Employee AMO contribution. DocType default 3% differs from setup (2%). |
| AMO Health Employer Rate | `amo_employer_rate` | Percent | 4 | 3.5 | Employer AMO contribution. DocType default 4% differs from setup (3.5%). |
| **PIT** section | | | | | |
| PIT Tax-Free Threshold (XOF Annual) | `pit_threshold` | Currency | 650,000 | 175,000 | Monthly PIT-free threshold. The label says "Annual" but the value in setup.py (175,000) and the calculator are monthly. |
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

## Edge cases and known limitations

1. **Multiple rate discrepancies in module docstring** (`calculators/mali.py:1–10`): The docstring states "INSS Pension: Employee 3.5%, Employer 7.5%" but the code defaults are `inss_employee_rate or 3.6` (3.6%) and `inss_employer_rate or 5.4` (5.4%). `setup.py:3844–3845` confirms 3.6%/5.4%. The docstring is incorrect on both values.

2. **Contributions are uncapped despite docstring claim** (`calculators/mali.py:58–60`): The docstring states "Capped at XOF 8x minimum wage" but `_get_contribution_base()` returns `gross` unconditionally without any ceiling. There is no `inss_ceiling` field in Mali Payroll Settings.

3. **`pit_threshold` field label is misleading** (`mali_payroll_settings.json:88`): The label reads "PIT Tax-Free Threshold (XOF Annual)" but the value (175,000) and the calculator code are monthly. The setup.py description says "INSS and AMO ceilings = 8x this value" referring to `minimum_wage`, not `pit_threshold`.

4. **DocType JSON defaults differ from setup.py**:
   - `inss_employer_rate`: JSON default 8.4%; setup sets 5.4%.
   - `amo_employee_rate`: JSON default 3%; setup sets 2%.
   - `amo_employer_rate`: JSON default 4%; setup sets 3.5%.
   - `pit_threshold`: JSON default 650,000 (matches docstring annual claim); setup sets 175,000 (monthly).

5. **INSS employer `_compute_inss_employer` docstring** (`mali.py:69`): Function docstring says "8.4% of capped base" but the default rate is 5.4% and the base is uncapped.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Mali PIT Return report](../reports/mali-pit-return.md)
- [Mali INSS Remittance report](../reports/mali-inss-remittance.md)
