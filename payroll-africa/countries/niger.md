---
title: Niger
order: 380
---

Niger is supported by the `NigerCalculator` using the CFA Franc (XOF). The calculator computes CNSS (Caisse Nationale de Sécurité Sociale) pension contributions, AMO (Assurance Maladie Obligatoire) health contributions, and the ITS progressive income tax using monthly bands as per Ordonnance N°2025-44. The site has no Niger employees; worked examples use `calculate_deductions`.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| CNSS Pension Employee | Employee | Gross pay (capped) | 5.25% (configurable) | `cnss_employee_rate`, `cnss_ceiling` |
| CNSS Pension Employer | Employer | Gross pay (capped) | 16.4% (configurable) | `cnss_employer_rate`, `cnss_ceiling` |
| AMO Health Employee | Employee | Gross pay (capped) | 2.5% (configurable) | `amo_employee_rate` |
| AMO Health Employer | Employer | Gross pay (capped) | 4.5% (configurable) | `amo_employer_rate` |
| PIT | Employee | Gross − CNSS employee − AMO employee | Progressive 0–35% monthly bands | `pit_bands`, `pit_threshold` |

**CNSS ceiling:** Live site value is 320,000 XOF/month (= 8 × 40,000 minimum wage), verified from `calculate_deductions` output. `setup.py:3906` sets `cnss_ceiling = 500,000`. The DocType JSON default is 500,000. The live site's 320,000 value indicates manual configuration after initial setup.

**PIT threshold:** 25,000 XOF/month.

## Settings

**Niger Payroll Settings** (`niger-payroll-settings`) is a single-instance DocType. Open at `/app/niger-payroll-settings`.

![Niger Payroll Settings form](../images/niger-01-settings.png)

| Field label | Fieldname | Type | DocType default | setup.py value | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | Reference date. |
| Enabled | `enabled` | Check | 1 | 1 | Enables Niger deductions. |
| **CNSS** section | | | | | |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 3.6 | 5.25 | Employee CNSS contribution. DocType default 3.6% is wrong; code and setup use 5.25%. |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 16.4 | 16.4 | Employer CNSS contribution. |
| CNSS Ceiling (XOF) | `cnss_ceiling` | Currency | 500,000 | 500,000 | Monthly gross ceiling for CNSS. Live site has 320,000 (manually set). |
| Monthly Minimum Wage (XOF) | `minimum_wage` | Currency | 40,000 | 40,000 | Reference minimum wage. |
| AMO Employee Rate | `amo_employee_rate` | Percent | 5 | 2.5 | AMO employee contribution. DocType default 5% differs from setup (2.5%). |
| AMO Employer Rate | `amo_employer_rate` | Percent | 5 | 4.5 | AMO employer contribution. DocType default 5% differs from setup (4.5%). |
| **PIT** section | | | | | |
| Tax-Free Threshold (XOF) | `pit_threshold` | Currency | 0 | 25,000 | Monthly PIT-free threshold. DocType default 0 differs from setup (25,000). |
| **Niger Tax Bands** section | | | | | |
| Niger Tax Bands | `pit_bands` | Table | — | — | Child table (`Niger PIT Band`) with monthly ITS bands. |

### Seeded PIT band rows

**Monthly** XOF thresholds, applied directly to monthly taxable income:

| From (XOF/month) | To (XOF/month) | Rate |
|---|---|---|
| 0 | 25,000 | 0% |
| 25,001 | 50,000 | 2% |
| 50,001 | 100,000 | 6% |
| 100,001 | 150,000 | 13% |
| 150,001 | 300,000 | 25% |
| 300,001 | 400,000 | 30% |
| 400,001 | 700,000 | 32% |
| 700,001 | 1,000,000 | 34% |
| 1,000,001 | unlimited | 35% |

## How PIT (ITS) is computed

`NigerCalculator._compute_pit()` (`calculators/niger.py:84`):

1. Taxable income = gross − CNSS employee − AMO employee.
2. If taxable ≤ `pit_threshold` (25,000), return 0.
3. Apply monthly bands directly to taxable income.

## Worked examples

Settings: `cnss_employee_rate=5.25`, `cnss_employer_rate=16.4`, `cnss_ceiling=320,000` (live), `amo_employee_rate=2.5`, `amo_employer_rate=4.5`, `pit_threshold=25,000`.

### Example 1 — XOF 80,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 4,200 (5.25% × 80,000) | Employee |
| AMO Health Employee | 2,000 (2.5%) | Employee |
| PIT | 1,927.92 | Employee |
| CNSS Pension Employer | 13,120 (16.4%) | Employer |
| AMO Health Employer | 3,600 (4.5%) | Employer |
| **Employee total** | **8,127.92** | |
| **Net pay** | **71,872.08** | |

PIT: Taxable = 80,000 − 4,200 − 2,000 = 73,800. (50,000−25,000)×2% + (73,800−50,000)×6% = 500 + 1,428 = **1,928**.

### Example 2 — XOF 200,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 10,500 (5.25%) | Employee |
| AMO Health Employee | 5,000 (2.5%) | Employee |
| PIT | 18,624.54 | Employee |
| CNSS Pension Employer | 32,800 (16.4%) | Employer |
| AMO Health Employer | 9,000 (4.5%) | Employer |
| **Employee total** | **34,124.54** | |
| **Net pay** | **165,875.46** | |

### Example 3 — XOF 600,000 gross (above CNSS ceiling)

CNSS ceiling = 320,000 XOF (live value).

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 16,800 (5.25% × 320,000) | Employee |
| AMO Health Employee | 8,000 (2.5% × 320,000 capped) | Employee |
| PIT | 133,562.92 | Employee |
| CNSS Pension Employer | 52,480 (16.4% × 320,000) | Employer |
| AMO Health Employer | 14,400 (4.5% × 320,000 capped) | Employer |
| **Employee total** | **158,362.92** | |
| **Net pay** | **441,637.08** | |

## Salary structure and components created by setup

`setup_niger()` (`setup.py:3889`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` |
|---|---|---|---|
| PIT | ITS | Deduction | No |
| CNSS Pension Employee | CNSSe | Deduction | **Yes** |
| CNSS Pension Employer | CNSSr | Employer Contribution | No |
| AMO Health Employee | AMOe | Deduction | **Yes** |
| AMO Health Employer | AMOr | Employer Contribution | No |

**Salary structure:** "Niger Payroll Template" (currency XOF).  
**Income Tax Slab:** "Niger ITS 2025" (currency XOF) with the same monthly bands.

## Reports

| Report | Slug |
|---|---|
| Niger PIT Return | [niger-pit-return](../reports/niger-pit-return.md) |
| Niger CNSS Remittance | [niger-cnss-remittance](../reports/niger-cnss-remittance.md) |

## Edge cases and known limitations

1. **Employer CNSS rate mismatch in module docstring** (`calculators/niger.py:4`): Docstring states "CNSS Pension: Employer 8.5%" but the code default is `cnss_employer_rate or 16.4` (16.4%). `setup.py:3905` confirms 16.4%. The docstring is incorrect.

2. **DocType JSON defaults for employee rate and AMO** (`niger_payroll_settings.json`): The JSON file has `cnss_employee_rate` default 3.6% (should be 5.25%), `amo_employee_rate` default 5% (should be 2.5%), `amo_employer_rate` default 5% (should be 4.5%), `pit_threshold` default 0 (should be 25,000). All these differ from `setup.py` and from the code's hard-coded fallbacks.

3. **CNSS ceiling discrepancy**: `setup.py` sets `cnss_ceiling = 500,000` but the live site has 320,000 XOF (= 8 × 40,000 minimum wage). The module docstring says "Contribution ceiling: XOF 8× minimum wage" which at 40,000 SMIG gives 320,000. It appears the live site was manually corrected to reflect this formula, but `setup.py` does not apply the formula.

4. **AMO ceiling not in settings form**: The AMO contributions use the CNSS ceiling (`cnss_ceiling`) as their cap. There is no separate `amo_ceiling` field in Niger Payroll Settings.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Niger PIT Return report](../reports/niger-pit-return.md)
- [Niger CNSS Remittance report](../reports/niger-cnss-remittance.md)
