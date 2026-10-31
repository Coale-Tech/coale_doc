---
title: Benin
order: 30
---

Benin is supported by the `BeninCalculator` using the CFA Franc (XOF). The calculator computes CNSS (Caisse Nationale de Sécurité Sociale) pension contributions and the ITS (Impôt sur les Traitements et Salaires) progressive income tax using monthly bands per the Code Général des Impôts (CGI) 2026. AMO health contributions are present in the settings but default to 0% and are effectively disabled. The site has no Benin employees; worked examples use `calculate_deductions`.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| CNSS Pension Employee | Employee | Gross pay (uncapped) | 3.6% (configurable) | `cnss_employee_rate` |
| CNSS Pension Employer | Employer | Gross pay (uncapped) | 15.4% (configurable) | `cnss_employer_rate` |
| AMO Health Employee | Employee | Gross pay | 0% (default; effectively disabled) | `amo_employee_rate` |
| AMO Health Employer | Employer | Gross pay | 0% (default; effectively disabled) | `amo_employer_rate` |
| PIT (ITS) | Employee | Gross − CNSS employee − AMO employee | Progressive 0–40% monthly bands | `pit_bands`, `pit_threshold` |

**CNSS contribution base:** `_get_contribution_base()` returns `gross` unconditionally — no ceiling is applied. `setup.py:4032` sets `cnss_ceiling = 0`; the code ignores `cnss_ceiling` in the contribution calculation.

**AMO:** The `amo_employee_rate` and `amo_employer_rate` settings default to 0 in both setup.py and the DocType JSON (after setup runs). The AMO components appear on salary slips with amount 0.00.

**PIT threshold:** 60,000 XOF/month.

## Settings

**Benin Payroll Settings** (`benin-payroll-settings`) is a single-instance DocType. Open at `/app/benin-payroll-settings`.

![Benin Payroll Settings form](../images/benin-01-settings.png)

| Field label | Fieldname | Type | DocType default | setup.py value | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | Reference date. |
| Enabled | `enabled` | Check | 1 | 1 | Enables Benin deductions. |
| **CNSS** section | | | | | |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 3.6 | 3.6 | Employee CNSS pension contribution. |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 15.4 | 15.4 | Employer CNSS pension contribution. |
| CNSS Ceiling (XOF) | `cnss_ceiling` | Currency | 500,000 | 0 (uncapped) | Ceiling field. Setup sets 0; code ignores it entirely. |
| Monthly Minimum Wage (XOF) | `minimum_wage` | Currency | 52,000 | 52,000 | Reference minimum wage (SMIG). |
| AMO Employee Rate | `amo_employee_rate` | Percent | 3.5 | 0 | AMO employee rate. DocType default 3.5% differs from setup (0). |
| AMO Employer Rate | `amo_employer_rate` | Percent | 3.5 | 0 | AMO employer rate. DocType default 3.5% differs from setup (0). |
| **PIT** section | | | | | |
| Tax-Free Threshold (XOF) | `pit_threshold` | Currency | 0 | 60,000 | Monthly ITS-free threshold. DocType default 0 differs from setup (60,000). |
| **Benin Tax Bands** section | | | | | |
| Benin Tax Bands | `pit_bands` | Table | — | — | Child table (`Benin PIT Band`) with monthly ITS bands. |

### Seeded PIT band rows

**Monthly** XOF thresholds applied directly to monthly taxable income:

| From (XOF/month) | To (XOF/month) | Rate |
|---|---|---|
| 0 | 60,000 | 0% |
| 60,001 | 150,000 | 10% |
| 150,001 | 250,000 | 15% |
| 250,001 | 500,000 | 19% |
| 500,001 | 1,000,000 | 30% |
| 1,000,001 | unlimited | 40% |

## How ITS (PIT) is computed

`BeninCalculator._compute_pit()` (`calculators/benin.py:84`):

1. Taxable income = gross − CNSS employee − AMO employee (AMO is 0 by default).
2. If taxable ≤ `pit_threshold` (60,000), return 0.
3. Apply monthly bands from `pit_bands` settings, or hard-coded bands above.

## Worked examples

Settings: `cnss_employee_rate=3.6`, `cnss_employer_rate=15.4`, no ceiling, `amo_employee_rate=0`, `amo_employer_rate=0`, `pit_threshold=60,000`.

### Example 1 — XOF 80,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 2,880 (3.6%) | Employee |
| AMO Health Employee | 0.00 | Employee |
| PIT (ITS) | 1,712 | Employee |
| CNSS Pension Employer | 12,320 (15.4%) | Employer |
| AMO Health Employer | 0.00 | Employer |
| **Employee total** | **4,592** | |
| **Net pay** | **75,408** | |

ITS: Taxable = 80,000 − 2,880 = 77,120. (77,120 − 60,000) × 10% = 17,120 × 10% = **1,712**.

### Example 2 — XOF 200,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 7,200 (3.6%) | Employee |
| AMO Health Employee | 0.00 | Employee |
| PIT (ITS) | 15,420 | Employee |
| CNSS Pension Employer | 30,800 (15.4%) | Employer |
| AMO Health Employer | 0.00 | Employer |
| **Employee total** | **22,620** | |
| **Net pay** | **177,380** | |

ITS: Taxable = 192,800. (150,000−60,000)×10% + (192,800−150,000)×15% = 9,000 + 6,420 = **15,420**.

### Example 3 — XOF 600,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 21,600 (3.6%) | Employee |
| AMO Health Employee | 0.00 | Employee |
| PIT (ITS) | 95,020 | Employee |
| CNSS Pension Employer | 92,400 (15.4%) | Employer |
| AMO Health Employer | 0.00 | Employer |
| **Employee total** | **116,620** | |
| **Net pay** | **483,380** | |

ITS: Taxable = 578,400. (150K−60K)×10% + (250K−150K)×15% + (500K−250K)×19% + (578.4K−500K)×30% = 9,000 + 15,000 + 47,500 + 23,520 = **95,020**.

## Salary structure and components created by setup

`setup_benin()` (`setup.py:4015`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` |
|---|---|---|---|
| PIT | ITS | Deduction | No |
| CNSS Pension Employee | CNSSe | Deduction | **Yes** |
| CNSS Pension Employer | CNSSr | Employer Contribution | No |

> **Note:** AMO components are **not** created by `setup_benin()`. If AMO rates are enabled in the future, the `AMO Health Employee` and `AMO Health Employer` salary components must be created manually or via a custom setup call.

**Salary structure:** "Benin Payroll Template" (currency XOF) — includes only PIT, CNSS Pension Employee, CNSS Pension Employer.  
**Income Tax Slab:** "Benin ITS 2026" (currency XOF) with the same monthly bands.

## Reports

| Report | Slug |
|---|---|
| Benin PIT Return | [benin-pit-return](../reports/benin-pit-return.md) |
| Benin CNSS Remittance | [benin-cnss-remittance](../reports/benin-cnss-remittance.md) |

## Edge cases and known limitations

1. **CNSS employer rate in module docstring is wrong** (`calculators/benin.py:4`): Docstring states "CNSS Pension: Employer 6.4%" but code default is `or 15.4` (15.4%) and setup.py sets 15.4%. The docstring is incorrect by a factor of more than 2.

2. **AMO described as present but coded as zero** (`calculators/benin.py:5`): Docstring claims "AMO Health: Employee 2%, Employer 4%" but the code defaults to 0%/0% (`or 0`), setup sets 0%/0%, and AMO components are not created by setup. The AMO rows do appear on salary slips with amount 0.00, creating visual noise.

3. **DocType JSON AMO defaults are non-zero** (`benin_payroll_settings.json`): `amo_employee_rate` default 3.5%, `amo_employer_rate` default 3.5% — these differ from setup.py (0%/0%) and code defaults (0%). If a fresh install uses only the DocType JSON defaults without running setup, AMO will be active at 3.5%.

4. **CNSS ceiling field exists but is ignored**: `cnss_ceiling` appears in the settings form (DocType JSON default 500,000). `setup.py` sets it to 0. The code (`_get_contribution_base`) never reads `cnss_ceiling` and always returns uncapped gross. The field has no effect.

5. **`pit_threshold` DocType default is 0**: If setup does not run, the tax-free threshold is 0 and ITS applies from the first XOF. Setup.py sets 60,000 as intended.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Benin PIT Return report](../reports/benin-pit-return.md)
- [Benin CNSS Remittance report](../reports/benin-cnss-remittance.md)
