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

**CNSS ceiling:** 320,000 XOF/month (= 8 × SMIG 40,000). Both setup.py and the DocType JSON default to 320,000. `_get_contribution_base()` reads `cnss_ceiling` directly.

**PIT threshold:** 25,000 XOF/month.

## Settings

**Niger Payroll Settings** (`niger-payroll-settings`) is a single-instance DocType. Open at `/app/niger-payroll-settings`.

![Niger Payroll Settings form](../images/niger-01-settings.png)

| Field label | Fieldname | Type | DocType default | setup.py value | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | Reference date. |
| Enabled | `enabled` | Check | 1 | 1 | Enables Niger deductions. |
| **CNSS** section | | | | | |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 5.25 | 5.25 | Employee CNSS contribution. |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 16.4 | 16.4 | Employer CNSS contribution. |
| CNSS Ceiling (XOF) | `cnss_ceiling` | Currency | 320,000 | 320,000 | Monthly gross ceiling for CNSS/AMO (= 8 × SMIG). |
| Monthly Minimum Wage (XOF) | `minimum_wage` | Currency | 40,000 | 40,000 | Reference minimum wage (SMIG). |
| AMO Employee Rate | `amo_employee_rate` | Percent | 2.5 | 2.5 | AMO employee contribution. |
| AMO Employer Rate | `amo_employer_rate` | Percent | 4.5 | 4.5 | AMO employer contribution. |
| **PIT** section | | | | | |
| Tax-Free Threshold (XOF) | `pit_threshold` | Currency | 25,000 | 25,000 | Monthly PIT-free threshold. |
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

Settings: `cnss_employee_rate=5.25`, `cnss_employer_rate=16.4`, `cnss_ceiling=320,000`, `amo_employee_rate=2.5`, `amo_employer_rate=4.5`, `pit_threshold=25,000`.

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

CNSS ceiling = 320,000 XOF (= 8 × SMIG 40,000).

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

1. **AMO ceiling not in settings form**: The AMO contributions use the CNSS ceiling (`cnss_ceiling`) as their cap. There is no separate `amo_ceiling` field in Niger Payroll Settings.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Niger PIT Return report](../reports/niger-pit-return.md)
- [Niger CNSS Remittance report](../reports/niger-cnss-remittance.md)
