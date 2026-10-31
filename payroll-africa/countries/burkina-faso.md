---
title: Burkina Faso
order: 50
---

Burkina Faso is supported by the `BurkinaFasoCalculator` using the CFA Franc (XOF). The calculator computes CNSS pension contributions, AMO (Assurance Maladie Obligatoire) health insurance, and the IUTS (Impôt Unique sur les Traitements et Salaires) progressive income tax using monthly bands. The site has no Burkina Faso employees; worked examples use `calculate_deductions`.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| CNSS Pension Employee | Employee | Gross pay (capped) | 8% (configurable) | `cnss_employee_rate`, `cnss_ceiling` |
| CNSS Pension Employer | Employer | Gross pay (capped) | 17.5% (configurable) | `cnss_employer_rate`, `cnss_ceiling` |
| AMO Health Employee | Employee | Gross pay (capped) | 2.5% (configurable) | `amo_employee_rate` |
| AMO Health Employer | Employer | Gross pay (capped) | 2.5% (configurable) | `amo_employer_rate` |
| PIT (IUTS) | Employee | Gross − CNSS employee − AMO employee | Progressive 0–25% monthly bands | `pit_bands`, `pit_threshold` |

**CNSS ceiling:** Live value 800,000 XOF/month (from setup.py and code default). Both CNSS and AMO contributions use this ceiling.

**PIT threshold:** 30,000 XOF/month.

## Settings

**Burkina Faso Payroll Settings** (`burkina-faso-payroll-settings`) is a single-instance DocType. Open at `/app/burkina-faso-payroll-settings`.

![Burkina Faso Payroll Settings form](../images/burkina-faso-01-settings.png)

| Field label | Fieldname | Type | DocType default | setup.py value | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | Reference date. |
| Enabled | `enabled` | Check | 1 | 1 | Enables Burkina Faso deductions. |
| **CNSS** section | | | | | |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 5.5 | 8 | Employee CNSS contribution. DocType default 5.5% is wrong; code default and setup use 8%. |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 16 | 17.5 | Employer CNSS contribution. DocType default 16% differs from setup (17.5%). |
| CNSS Ceiling (XOF) | `cnss_ceiling` | Currency | 540,000 | 800,000 | Monthly gross ceiling for CNSS/AMO. DocType default 540,000 differs from setup (800,000). |
| Monthly Minimum Wage (XOF) | `minimum_wage` | Currency | 65,000 | 45,000 | Reference minimum wage. DocType default 65,000 differs from setup (45,000). |
| AMO Employee Rate | `amo_employee_rate` | Percent | 2.5 | 2.5 | AMO employee contribution. |
| AMO Employer Rate | `amo_employer_rate` | Percent | 4 | 2.5 | AMO employer contribution. DocType default 4% differs from setup (2.5%). |
| **PIT** section | | | | | |
| Tax-Free Threshold (XOF) | `pit_threshold` | Currency | 0 | 30,000 | Monthly IUTS-free threshold. DocType default 0 differs from setup (30,000). |
| **Burkina Faso Tax Bands** section | | | | | |
| Burkina Faso Tax Bands | `pit_bands` | Table | — | — | Child table (`Burkina Faso PIT Band`) with monthly IUTS bands. |

### Seeded PIT band rows

**Monthly** XOF thresholds applied directly to monthly taxable income:

| From (XOF/month) | To (XOF/month) | Rate |
|---|---|---|
| 0 | 30,000 | 0% |
| 30,001 | 50,000 | 12.1% |
| 50,001 | 80,000 | 13.9% |
| 80,001 | 120,000 | 15.7% |
| 120,001 | 170,000 | 18.4% |
| 170,001 | 250,000 | 21.7% |
| 250,001 | unlimited | 25% |

## How IUTS (PIT) is computed

`BurkinaFasoCalculator._compute_pit()` (`calculators/burkina_faso.py:82`):

1. Taxable income = gross − CNSS employee − AMO employee.
2. If taxable ≤ `pit_threshold` (30,000), return 0.
3. Apply monthly bands directly. No hard-coded fallback to the settings bands — the code reads from `self.settings.pit_bands` if populated, otherwise uses inline brackets.

> **Note:** The IUTS in Burkina Faso uses non-round rates (12.1%, 13.9%, 15.7%, 18.4%, 21.7%) which represent the combined IUTS tax including the 1.5% professional tax (TPA) integrated since the 2025/2026 reform.

## Worked examples

Settings: `cnss_employee_rate=8`, `cnss_employer_rate=17.5`, `cnss_ceiling=800,000`, `amo_employee_rate=2.5`, `amo_employer_rate=2.5`, `pit_threshold=30,000`.

### Example 1 — XOF 80,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 6,400 (8% × 80,000) | Employee |
| AMO Health Employee | 2,000 (2.5%) | Employee |
| PIT (IUTS) | 5,422.40 | Employee |
| CNSS Pension Employer | 14,000 (17.5%) | Employer |
| AMO Health Employer | 2,000 (2.5%) | Employer |
| **Employee total** | **13,822.40** | |
| **Net pay** | **66,177.60** | |

IUTS: Taxable = 80,000 − 6,400 − 2,000 = 71,600. (50,000−30,000)×12.1% + (71,600−50,000)×13.9% = 2,420 + 3,002.40 = **5,422.40**.

### Example 2 — XOF 200,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 16,000 (8%) | Employee |
| AMO Health Employee | 5,000 (2.5%) | Employee |
| PIT (IUTS) | 24,023 | Employee |
| CNSS Pension Employer | 35,000 (17.5%) | Employer |
| AMO Health Employer | 5,000 (2.5%) | Employer |
| **Employee total** | **45,023** | |
| **Net pay** | **154,977** | |

IUTS: Taxable = 179,000. Bands: (50K−30K)×12.1% + (80K−50K)×13.9% + (120K−80K)×15.7% + (170K−120K)×18.4% + (179K−170K)×21.7% = 2,420 + 4,170 + 6,280 + 9,200 + 1,953 = **24,023**.

### Example 3 — XOF 600,000 gross

| Component | Amount (XOF) | Party |
|---|---|---|
| CNSS Pension Employee | 48,000 (8%) | Employee |
| AMO Health Employee | 15,000 (2.5%) | Employee |
| PIT (IUTS) | 111,180 | Employee |
| CNSS Pension Employer | 105,000 (17.5%) | Employer |
| AMO Health Employer | 15,000 (2.5%) | Employer |
| **Employee total** | **174,180** | |
| **Net pay** | **425,820** | |

IUTS: Taxable = 537,000. (50K−30K)×12.1% + (80K−50K)×13.9% + (120K−80K)×15.7% + (170K−120K)×18.4% + (250K−170K)×21.7% + (537K−250K)×25% = 2,420 + 4,170 + 6,280 + 9,200 + 17,360 + 71,750 = **111,180**.

## Salary structure and components created by setup

`setup_burkina_faso()` (`setup.py:3954`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` |
|---|---|---|---|
| PIT | IUTS | Deduction | No |
| CNSS Pension Employee | CNSSe | Deduction | **Yes** |
| CNSS Pension Employer | CNSSr | Employer Contribution | No |
| AMO Health Employee | AMOe | Deduction | **Yes** |
| AMO Health Employer | AMOr | Employer Contribution | No |

**Salary structure:** "Burkina Faso Payroll Template" (currency XOF).  
**Income Tax Slab:** "Burkina Faso IUTS 2026" (currency XOF) with the same monthly bands.

## Reports

| Report | Slug |
|---|---|
| Burkina Faso PIT Return | [burkina-faso-pit-return](../reports/burkina-faso-pit-return.md) |
| Burkina Faso CNSS Remittance | [burkina-faso-cnss-remittance](../reports/burkina-faso-cnss-remittance.md) |

## Edge cases and known limitations

1. **Multiple DocType JSON defaults incorrect** (`burkina_faso_payroll_settings.json`):
   - `cnss_employee_rate`: JSON default 5.5%, code default 8%, setup 8% — JSON is wrong.
   - `cnss_employer_rate`: JSON default 16%, code default 17.5%, setup 17.5% — JSON is wrong.
   - `cnss_ceiling`: JSON default 540,000, code default 800,000, setup 800,000 — JSON is wrong.
   - `minimum_wage`: JSON default 65,000, setup 45,000 — JSON is wrong.
   - `amo_employer_rate`: JSON default 4%, code default 2.5%, setup 2.5% — JSON is wrong.
   - `pit_threshold`: JSON default 0, setup 30,000 — JSON is wrong.

2. **Module docstring rate errors** (`calculators/burkina_faso.py:4–5`): Docstring states "CNSS Pension: Employee 5.5%, Employer 9.5%; AMO Health: Employee 3%, Employer 5%" — all four values are incorrect per the code and setup.

3. **AMO uses the same ceiling as CNSS**: There is no separate AMO ceiling field; both AMO and CNSS use `cnss_ceiling`. This means AMO contributions are capped at 800,000 XOF/month for both parties.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Burkina Faso PIT Return report](../reports/burkina-faso-pit-return.md)
- [Burkina Faso CNSS Remittance report](../reports/burkina-faso-cnss-remittance.md)
