---
title: Rwanda
order: 400
---

Rwanda pays in RWF (Rwandan Franc). The Rwanda calculator works out RSSB pension, maternity leave contributions, CBHI and occupational hazards. PAYE comes from HRMS, which applies the Income Tax Slab **"Rwanda PAYE 2025"**. Rwanda is fully implemented.

## Statutory deductions

| Salary Component | Payer | Basis | Rate | Settings field |
|---|---|---|---|---|
| Pension Employee RW | Employee | Gross pay | 6% | `pension_employee_rate` |
| Pension Employer RW | Employer only | Gross pay | 6% | `pension_employer_rate` |
| Maternity Employee RW | Employee | Gross pay | 0.3% | `maternity_employee_rate` |
| Maternity Employer RW | Employer only | Gross pay | 0.3% | `maternity_employer_rate` |
| CBHI RW | Employee | Gross pay | 0.5% | `cbhi_rate` |
| Occupational Hazards RW | Employer only | Gross pay | 2% | `occupational_hazards_rate` |
| PAYE RW | Employee | Gross − Pension Employee RW (HRMS, annualised) | Income Tax Slab bands | Income Tax Slab "Rwanda PAYE 2025" (not `paye_bands`) |

Pension Employee RW has **Exempted From Income Tax** ticked. Maternity Employee RW and CBHI RW are not exempt, so they do not reduce PAYE. Pension Employer RW, Maternity Employer RW and Occupational Hazards RW are Employer Contribution components. Rwanda must also be enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

## Settings

**Rwanda Payroll Settings** (`issingle: 1`).

![Rwanda Payroll Settings form](../images/rwanda-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rates effective date |
| Enabled (informational) | `enabled` | Check | 1 | No effect: no code reads it. The switch is the **Rwanda** check (`enable_rwanda`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| Employee Rate (Pension) | `pension_employee_rate` | Percent | 6 | RSSB pension employee rate (% of gross) |
| Employer Rate (Pension) | `pension_employer_rate` | Percent | 6 | RSSB pension employer rate (% of gross) |
| Employee Rate (Maternity) | `maternity_employee_rate` | Percent | 0.3 | Maternity leave employee rate (% of gross) |
| Employer Rate (Maternity) | `maternity_employer_rate` | Percent | 0.3 | Maternity leave employer rate (% of gross) |
| CBHI Rate | `cbhi_rate` | Percent | 0.5 | Community-Based Health Insurance rate (% of gross, employee only) |
| Occupational Hazards Rate | `occupational_hazards_rate` | Percent | 2 | Occupational hazards employer rate (% of gross) |
| PAYE Bands | `paye_bands` | Table → Rwanda PAYE Band | See below | Monthly PAYE bands (RWF) — for reference only. The Income Tax Slab "Rwanda PAYE 2025" holds annual equivalents (each boundary × 12). Never read by the calculator or HRMS. |

**PAYE Bands child table (Rwanda PAYE Band):**

| # | From Amount (RWF) | To Amount (RWF) | Rate |
|---|---|---|---|
| 1 | 0 | 60,000 | 0% |
| 2 | 60,001 | 100,000 | 10% |
| 3 | 100,001 | 200,000 | 20% |
| 4 | 200,001 | 0 (unlimited) | 30% |

## How PAYE is computed

`RwandaCalculator.compute()` (`calculators/rwanda.py:9-38`) has no PAYE line. **PAYE RW** has **Variable Based On Taxable Salary** ticked, so HRMS works it out from the Income Tax Slab "Rwanda PAYE 2025":

1. Annual taxable income = (gross − Pension Employee RW) × 12 (January projection).
2. Apply the annual slab bands (0–720,000 @ 0%; 720,001–1,200,000 @ 10%; 1,200,001–2,400,000 @ 20%; 2,400,001+ @ 30%).
3. Monthly PAYE = (annual tax − PAYE already deducted) ÷ remaining payroll periods. When every month's slip is present, each month gets annual tax ÷ 12.

The `fix_east_africa_annual_slabs` patch updated the slab boundaries to annual values (monthly × 12). New installs receive the correct annual slab from `setup.py` directly.

## Worked examples

Settings in force (live): pension 6% / 6%, maternity 0.3% / 0.3%, CBHI 0.5%, occupational hazards 2%. PAYE is the annual-slab result (annual tax ÷ 12).

| Line (RWF) | Gross 80,000 | Gross 250,000 | Gross 1,000,000 |
|---|---|---|---|
| Pension Employee RW | 4,800.00 | 15,000.00 | 60,000.00 |
| Maternity Employee RW | 240.00 | 750.00 | 3,000.00 |
| CBHI RW | 400.00 | 1,250.00 | 5,000.00 |
| Pension Employer RW | 4,800.00 | 15,000.00 | 60,000.00 |
| Maternity Employer RW | 240.00 | 750.00 | 3,000.00 |
| Occupational Hazards RW | 1,600.00 | 5,000.00 | 20,000.00 |
| Annual taxable income | 902,400 | 2,820,000 | 11,280,000 |
| Annual PAYE | 18,240 | 414,000 | 2,952,000 |
| Monthly PAYE RW | 1,520.00 | 34,500.00 | 246,000.00 |
| Employee total (incl. PAYE) | 6,960.00 | 51,500.00 | 314,000.00 |

### Salary slip verification

The screenshot below shows a January 2026 draft salary slip for an employee on the **Demo Payroll - Rwanda** structure (gross RWF 250,000):

![Rwanda salary slip: earnings and deductions](../images/rwanda-02-salary-slip.png)

| Line | Amount (RWF) |
|---|---|
| Pension Employee RW | 15,000.00 |
| Maternity Employee RW | 750.00 |
| CBHI RW | 1,250.00 |
| PAYE RW | 34,500.00 |
| Total Deduction | 51,500.00 |

## Salary structure and components created by setup

`setup_rwanda()` (`setup.py:796`) creates the settings, the components below, the slab "Rwanda PAYE 2025" (RWF, the four bands above) and the structure **"Rwanda Payroll Template"** (RWF). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PAYE RW | PAYERW | Deduction | No | Yes |
| Pension Employee RW | PENSeRW | Deduction | Yes | No |
| Pension Employer RW | PENSrRW | Employer Contribution | No | No |
| Maternity Employee RW | MATeRW | Deduction | No | No |
| Maternity Employer RW | MATrRW | Employer Contribution | No | No |
| CBHI RW | CBHIRW | Deduction | No | No |
| Occupational Hazards RW | OCCHRW | Employer Contribution | No | No |

## Reports

- [RRA Unified Declaration](../reports/rra-unified-declaration.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### Income Tax Slab "Rwanda PAYE 2025" was initially misconfigured

- **Where:** `setup.py` `_create_rwanda_income_tax_slab` before the `fix_east_africa_annual_slabs` patch.
- **Fixed:** patch updated each boundary to its annual equivalent (× 12). New installs get the correct annual slab directly.
- **Residual:** the `paye_bands` table in Rwanda Payroll Settings still holds the original monthly values; it is never read, so this has no effect.

### `paye_bands` unused

- **Detail:** the settings table is never read (`rwanda.py:37`).

### CBHI base

- **Where:** `rwanda.py:29-31`.
- **Detail:** CBHI is `cbhi_rate` × **gross**. There is no employer CBHI field.

> **Unverified:** the statutory CBHI base (gross vs. net pay) was not checked against an RRA source.

### Maternity and CBHI do not reduce PAYE

- **Detail:** this was confirmed on the January slip, where only pension was exempt.

### Setup never refreshes rates

- **Where:** `setup.py:811`.
- **Detail:** the early return applies once PAYE bands exist.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Burundi](burundi.md), [Kenya](kenya.md)
