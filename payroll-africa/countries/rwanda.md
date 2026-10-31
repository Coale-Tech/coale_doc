---
title: Rwanda
order: 400
---

Rwanda pays in RWF (Rwandan Franc). The Rwanda calculator works out RSSB pension, maternity leave contributions, CBHI and occupational hazards. PAYE comes from HRMS, which applies the Income Tax Slab **"Rwanda PAYE 2025"**. Rwanda is fully implemented, but read [PAYE uses monthly bands as annual bands](#paye-uses-monthly-bands-as-annual-bands) before you trust any PAYE figure.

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
| Enabled | `enabled` | Check | 1 | Has no effect: no code reads it. The switch is the **Rwanda** check (`enable_rwanda`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| Employee Rate (Pension) | `pension_employee_rate` | Percent | 6 | RSSB pension employee rate (% of gross) |
| Employer Rate (Pension) | `pension_employer_rate` | Percent | 6 | RSSB pension employer rate (% of gross) |
| Employee Rate (Maternity) | `maternity_employee_rate` | Percent | 0.3 | Maternity leave employee rate (% of gross) |
| Employer Rate (Maternity) | `maternity_employer_rate` | Percent | 0.3 | Maternity leave employer rate (% of gross) |
| CBHI Rate | `cbhi_rate` | Percent | 0.5 | Community-Based Health Insurance rate (% of gross, employee only) |
| Occupational Hazards Rate | `occupational_hazards_rate` | Percent | 2 | Occupational hazards employer rate (% of gross) |
| PAYE Bands | `paye_bands` | Table → Rwanda PAYE Band | See below | Progressive monthly PAYE bands (RWF). **Not read by the calculator** |

**PAYE Bands child table (Rwanda PAYE Band):**

| # | From Amount (RWF) | To Amount (RWF) | Rate |
|---|---|---|---|
| 1 | 0 | 60,000 | 0% |
| 2 | 60,001 | 100,000 | 10% |
| 3 | 100,001 | 200,000 | 20% |
| 4 | 200,001 | 0 (unlimited) | 30% |

## How PAYE is computed

`RwandaCalculator.compute()` (`calculators/rwanda.py:9-38`) has no PAYE line (comment at line 37). **PAYE RW** has **Variable Based On Taxable Salary** ticked, so HRMS works it out from the slab on the Salary Structure Assignment:

1. Annual taxable income = (gross − Pension Employee RW) projected over the payroll year.
2. Each slab band contributes (upper − from + 1) × rate on that **annual** figure.
3. Monthly PAYE = (annual tax − PAYE already deducted this year) ÷ remaining payroll periods.

The slab created by setup holds the **monthly** bands (0–60,000, 60,001–100,000, …), and HRMS reads them as annual. The slab is a draft (docstatus 0) on this site.

## Worked examples

Settings in force (live): pension 6% / 6%, maternity 0.3% / 0.3%, CBHI 0.5%, occupational hazards 2%. Contribution lines come from `payroll_africa.api.calculate_deductions` (country `Rwanda`) on this site. "PAYE (HRMS)" is the slab formula for a January slip; the RWF 250,000 case matches the real January 2026 slip (67,500). "PAYE (monthly bands)" is a hand calculation that uses the stored monthly band boundaries as written (each band's width is `to − from`, where `from` is the previous `to` + 1). It can therefore sit a fraction of a franc per band below a calculation with exact band widths. **It is not produced by the app.**

| Line (RWF) | Gross 80,000 | Gross 250,000 | Gross 1,000,000 |
|---|---|---|---|
| Pension Employee RW | 4,800.00 | 15,000.00 | 60,000.00 |
| Maternity Employee RW | 240.00 | 750.00 | 3,000.00 |
| CBHI RW | 400.00 | 1,250.00 | 5,000.00 |
| Employee total (calculator) | 5,440.00 | 17,000.00 | 68,000.00 |
| Pension Employer RW | 4,800.00 | 15,000.00 | 60,000.00 |
| Maternity Employer RW | 240.00 | 750.00 | 3,000.00 |
| Occupational Hazards RW | 1,600.00 | 5,000.00 | 20,000.00 |
| Employer total (calculator) | 6,640.00 | 20,750.00 | 83,000.00 |
| Monthly taxable income | 75,200 | 235,000 | 940,000 |
| PAYE RW (HRMS, January slip) | 19,560.00 | 67,500.00 | 279,000.00 |
| PAYE (monthly bands, hand calculation) | 1,519.90 | 34,499.40 | 245,999.40 |

### Real salary slip

A submitted March 2026 slip (2026-03-01 to 2026-03-31) for a demo employee on "Demo Payroll - Rwanda" with the slab "Rwanda PAYE 2025", gross RWF 250,000:

![Rwanda salary slip: earnings and deductions](../images/rwanda-02-salary-slip.png)

| Line | Slip | Calculator / formula | Match |
|---|---|---|---|
| Pension Employee RW | 15,000.00 | 15,000.00 | Yes |
| Maternity Employee RW | 750.00 | 750.00 | Yes |
| CBHI RW | 1,250.00 | 1,250.00 | Yes |
| Pension Employer RW / Maternity Employer RW / Occupational Hazards RW | 15,000 / 750 / 5,000 | same | Yes |
| PAYE RW | 67,200.00 | HRMS: (739,500 projected annual tax − 67,500 deducted in January) ÷ 10 remaining periods = 67,200 | Yes for HRMS. There is no February slip. The monthly-band figure would be 34,499.40 |
| Total Deduction | 84,200.00 | 17,000 + 67,200 | Yes |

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

### PAYE uses monthly bands as annual bands

- **Where:** `setup.py` `_create_rwanda_income_tax_slab`.
- **Expected:** 34,499.40 at gross 250,000 (monthly bands).
- **Actual:** 67,500 (January) / 67,200 (March slip).
- **Workaround:** multiply every slab band by 12.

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
