---
title: Burundi
order: 50
---

Burundi pays in BIF (Burundian Franc). The Burundi calculator works out INSS social insurance, work-injury insurance, health insurance and the training fund. PAYE comes from HRMS, which applies the Income Tax Slab **"Burundi PAYE 2025"**. Burundi is fully implemented, but read [PAYE uses monthly bands as annual bands](#paye-uses-monthly-bands-as-annual-bands) before you trust any PAYE figure.

## Statutory deductions

| Salary Component | Payer | Basis | Rate | Settings field |
|---|---|---|---|---|
| INSS Employee BI | Employee | Gross pay | 4% | `inss_employee_rate` |
| INSS Employer BI | Employer only | Gross pay | 6% | `inss_employer_rate` |
| Work Injury BI | Employer only | Gross pay | 3% | `work_injury_rate` |
| Health Insurance Employee BI | Employee | Gross pay | 3% | `health_employee_rate` |
| Health Insurance Employer BI | Employer only | Gross pay | 3% | `health_employer_rate` |
| Training Fund Employee BI | Employee | Gross pay | 1% | `training_employee_rate` |
| Training Fund Employer BI | Employer only | Gross pay | 1% | `training_employer_rate` |
| PAYE BI | Employee | Gross − INSS Employee BI (HRMS, annualised) | Income Tax Slab bands | Income Tax Slab "Burundi PAYE 2025" (not `paye_bands`) |

INSS Employee BI has **Exempted From Income Tax** ticked. Health Insurance Employee BI and Training Fund Employee BI are not exempt. The employer lines are Employer Contribution components. Burundi must also be enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

## Settings

**Burundi Payroll Settings** (`issingle: 1`).

![Burundi Payroll Settings form](../images/burundi-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rates effective date |
| Enabled | `enabled` | Check | 1 | Has no effect: no code reads it. The switch is the **Burundi** check (`enable_burundi`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| INSS Employee Rate | `inss_employee_rate` | Percent | 4 | INSS employee contribution rate (% of gross) |
| INSS Employer Rate | `inss_employer_rate` | Percent | 6 | INSS employer contribution rate (% of gross) |
| Work Injury Rate | `work_injury_rate` | Percent | 3 | Work injury insurance rate (% of gross, employer only) |
| Health Insurance Employee Rate | `health_employee_rate` | Percent | 3 | Health insurance employee rate (% of gross) |
| Health Insurance Employer Rate | `health_employer_rate` | Percent | 3 | Health insurance employer rate (% of gross) |
| Training Fund Employee Rate | `training_employee_rate` | Percent | 1 | Training fund employee rate (% of gross) |
| Training Fund Employer Rate | `training_employer_rate` | Percent | 1 | Training fund employer rate (% of gross) |
| PAYE Bands | `paye_bands` | Table → Burundi PAYE Band | See below | Progressive monthly PAYE bands (BIF). **Not read by the calculator** |

**PAYE Bands child table (Burundi PAYE Band):**

| # | From Amount (BIF) | To Amount (BIF) | Rate |
|---|---|---|---|
| 1 | 0 | 150,000 | 0% |
| 2 | 150,001 | 300,000 | 20% |
| 3 | 300,001 | 600,000 | 25% |
| 4 | 600,001 | 0 (unlimited) | 30% |

## How PAYE is computed

`BurundiCalculator.compute()` (`calculators/burundi.py:9-42`) has no PAYE line (comment at line 41). **PAYE BI** has **Variable Based On Taxable Salary** ticked, so HRMS works it out from the slab on the Salary Structure Assignment:

1. Annual taxable income = (gross − INSS Employee BI) projected over the payroll year.
2. Each slab band contributes (upper − from + 1) × rate on that **annual** figure.
3. Monthly PAYE = (annual tax − PAYE already deducted this year) ÷ remaining payroll periods.

The slab created by setup (`setup.py:1058`) holds the **monthly** bands (0–150,000, 150,001–300,000, …), and HRMS reads them as annual. The slab is a draft (docstatus 0) on this site.

## Worked examples

Settings in force (live): INSS 4% / 6%, work injury 3%, health 3% / 3%, training 1% / 1%. Contribution lines come from `payroll_africa.api.calculate_deductions` (country `Burundi`) on this site. "PAYE (HRMS)" is the slab formula for a January slip; the BIF 500,000 case matches the real January 2026 slip (137,750). "PAYE (monthly bands)" is a hand calculation that uses the stored monthly band boundaries as written (each band's width is `to − from`, where `from` is the previous `to` + 1). It can therefore sit a fraction of a franc per band below a calculation with exact band widths. **It is not produced by the app.**

| Line (BIF) | Gross 200,000 | Gross 500,000 | Gross 1,500,000 |
|---|---|---|---|
| INSS Employee BI | 8,000.00 | 20,000.00 | 60,000.00 |
| Health Insurance Employee BI | 6,000.00 | 15,000.00 | 45,000.00 |
| Training Fund Employee BI | 2,000.00 | 5,000.00 | 15,000.00 |
| Employee total (calculator) | 16,000.00 | 40,000.00 | 120,000.00 |
| INSS Employer BI | 12,000.00 | 30,000.00 | 90,000.00 |
| Work Injury BI | 6,000.00 | 15,000.00 | 45,000.00 |
| Health Insurance Employer BI | 6,000.00 | 15,000.00 | 45,000.00 |
| Training Fund Employer BI | 2,000.00 | 5,000.00 | 15,000.00 |
| Employer total (calculator) | 26,000.00 | 65,000.00 | 195,000.00 |
| Monthly taxable income | 192,000 | 480,000 | 1,440,000 |
| PAYE BI (HRMS, January slip) | 51,350.00 | 137,750.00 | 425,750.00 |
| PAYE (monthly bands, hand calculation) | 8,399.80 | 74,999.55 | 356,999.25 |

### Real salary slip

A submitted March 2026 slip (2026-03-01 to 2026-03-31) for a demo employee on "Demo Payroll - Burundi" with the slab "Burundi PAYE 2025", gross BIF 500,000:

![Burundi salary slip: earnings and deductions](../images/burundi-02-salary-slip.png)

| Line | Slip | Calculator / formula | Match |
|---|---|---|---|
| INSS Employee BI | 20,000.00 | 20,000.00 | Yes |
| Health Insurance Employee BI | 15,000.00 | 15,000.00 | Yes |
| Training Fund Employee BI | 5,000.00 | 5,000.00 | Yes |
| Employer lines (INSS / Work Injury / Health / Training) | 30,000 / 15,000 / 15,000 / 5,000 | same | Yes |
| PAYE BI | 137,125.00 | HRMS: (1,509,000 projected annual tax − 137,750 deducted in January) ÷ 10 remaining periods = 137,125 | Yes for HRMS. There is no February slip. The monthly-band figure would be 74,999.55 |
| Total Deduction | 177,125.00 | 40,000 + 137,125 | Yes |

## Salary structure and components created by setup

`setup_burundi()` (`setup.py:929`) creates the settings, the components below, the slab "Burundi PAYE 2025" (BIF, the four bands above) and the structure **"Burundi Payroll Template"** (BIF). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PAYE BI | PAYEBI | Deduction | No | Yes |
| INSS Employee BI | INSSeBl | Deduction | Yes | No |
| INSS Employer BI | INSSrBI | Employer Contribution | No | No |
| Work Injury BI | WINJBI | Employer Contribution | No | No |
| Health Insurance Employee BI | HIeBI | Deduction | No | No |
| Health Insurance Employer BI | HIrBI | Employer Contribution | No | No |
| Training Fund Employee BI | TFeBI | Deduction | No | No |
| Training Fund Employer BI | TFrBI | Employer Contribution | No | No |

## Reports

- [INSS Burundi Remittance](../reports/inss-burundi-remittance.md)
- [OBR PAYE Return](../reports/obr-paye-return.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### PAYE uses monthly bands as annual bands

- **Where:** `setup.py:1058`.
- **Expected:** 74,999.55 at gross 500,000 (monthly bands).
- **Actual:** 137,750 (January) / 137,125 (March slip).
- **Workaround:** multiply every slab band by 12.

### `paye_bands` unused

- **Where:** `burundi.py:41`.

### INSS has no ceiling

- **Detail:** INSS is rate × gross with no cap field.

> **Unverified:** whether Burundi INSS has a statutory contribution ceiling was not checked against a primary source.

### Health insurance and training fund do not reduce PAYE

- **Detail:** this was confirmed on the January slip.

### Abbreviation typo

- **Where:** `setup.py:985`.
- **Detail:** INSS Employee BI has abbreviation `INSSeBl` (lowercase L) where `INSSeBI` was clearly intended. Salary-structure formulas that reference the abbreviation must use `INSSeBl`.

### Setup never refreshes rates

- **Where:** `setup.py:944`.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Rwanda](rwanda.md), [Tanzania](tanzania.md)
