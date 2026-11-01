---
title: Burundi
order: 60
---

Burundi pays in BIF (Burundian Franc). The Burundi calculator works out INSS social insurance, work-injury insurance, health insurance and the training fund. PAYE comes from HRMS, which applies the Income Tax Slab **"Burundi PAYE 2025"**. Burundi is fully implemented.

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
| Enabled (informational) | `enabled` | Check | 1 | No effect: no code reads it. The switch is the **Burundi** check (`enable_burundi`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| INSS Employee Rate | `inss_employee_rate` | Percent | 4 | INSS employee contribution rate (% of gross) |
| INSS Employer Rate | `inss_employer_rate` | Percent | 6 | INSS employer contribution rate (% of gross) |
| Work Injury Rate | `work_injury_rate` | Percent | 3 | Work injury insurance rate (% of gross, employer only) |
| Health Insurance Employee Rate | `health_employee_rate` | Percent | 3 | Health insurance employee rate (% of gross) |
| Health Insurance Employer Rate | `health_employer_rate` | Percent | 3 | Health insurance employer rate (% of gross) |
| Training Fund Employee Rate | `training_employee_rate` | Percent | 1 | Training fund employee rate (% of gross) |
| Training Fund Employer Rate | `training_employer_rate` | Percent | 1 | Training fund employer rate (% of gross) |
| PAYE Bands | `paye_bands` | Table → Burundi PAYE Band | See below | Monthly PAYE bands (BIF) — for reference only. The Income Tax Slab "Burundi PAYE 2025" holds annual equivalents (each boundary × 12). Never read by the calculator or HRMS. |

**PAYE Bands child table (Burundi PAYE Band):**

| # | From Amount (BIF) | To Amount (BIF) | Rate |
|---|---|---|---|
| 1 | 0 | 150,000 | 0% |
| 2 | 150,001 | 300,000 | 20% |
| 3 | 300,001 | 600,000 | 25% |
| 4 | 600,001 | 0 (unlimited) | 30% |

## How PAYE is computed

`BurundiCalculator.compute()` (`calculators/burundi.py:9-42`) has no PAYE line. **PAYE BI** has **Variable Based On Taxable Salary** ticked, so HRMS works it out from the Income Tax Slab "Burundi PAYE 2025":

1. Annual taxable income = (gross − INSS Employee BI) × 12 (January projection).
2. Apply the annual slab bands (0–1,800,000 @ 0%; 1,800,001–3,600,000 @ 20%; 3,600,001–7,200,000 @ 25%; 7,200,001+ @ 30%).
3. Monthly PAYE = (annual tax − PAYE already deducted) ÷ remaining payroll periods. When every month's slip is present, each month gets annual tax ÷ 12.

The `fix_east_africa_annual_slabs` patch updated the slab boundaries to annual values (monthly × 12). New installs receive the correct annual slab from `setup.py` directly.

## Worked examples

Settings in force (live): INSS 4% / 6%, work injury 3%, health 3% / 3%, training 1% / 1%. PAYE is the annual-slab result (annual tax ÷ 12).

| Line (BIF) | Gross 200,000 | Gross 500,000 | Gross 1,500,000 |
|---|---|---|---|
| INSS Employee BI | 8,000.00 | 20,000.00 | 60,000.00 |
| Health Insurance Employee BI | 6,000.00 | 15,000.00 | 45,000.00 |
| Training Fund Employee BI | 2,000.00 | 5,000.00 | 15,000.00 |
| INSS Employer BI | 12,000.00 | 30,000.00 | 90,000.00 |
| Work Injury BI | 6,000.00 | 15,000.00 | 45,000.00 |
| Health Insurance Employer BI | 6,000.00 | 15,000.00 | 45,000.00 |
| Training Fund Employer BI | 2,000.00 | 5,000.00 | 15,000.00 |
| Annual taxable income | 2,304,000 | 5,760,000 | 17,280,000 |
| Annual PAYE | 100,800 | 900,000 | 4,284,000 |
| Monthly PAYE BI | 8,400.00 | 75,000.00 | 357,000.00 |
| Employee total (incl. PAYE) | 24,400.00 | 115,000.00 | 477,000.00 |

### Salary slip verification

The screenshot below shows a January 2026 draft salary slip for an employee on the **Demo Payroll - Burundi** structure (gross BIF 500,000):

![Burundi salary slip: earnings and deductions](../images/burundi-02-salary-slip.png)

| Line | Amount (BIF) |
|---|---|
| INSS Employee BI | 20,000.00 |
| Health Insurance Employee BI | 15,000.00 |
| Training Fund Employee BI | 5,000.00 |
| PAYE BI | 75,000.00 |
| Total Deduction | 115,000.00 |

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

### Income Tax Slab "Burundi PAYE 2025" was initially misconfigured

- **Where:** `setup.py:1058` before the `fix_east_africa_annual_slabs` patch.
- **Fixed:** patch updated each boundary to its annual equivalent (× 12). New installs get the correct annual slab directly.
- **Residual:** the `paye_bands` table in Burundi Payroll Settings still holds the original monthly values; it is never read, so this has no effect.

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
