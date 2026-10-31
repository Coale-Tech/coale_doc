---
title: Tanzania
order: 490
---

Tanzania pays in TZS (Tanzanian Shilling). The Tanzania calculator works out NSSF, the Skills Development Levy (SDL) and the Workers Compensation Fund (WCF). PAYE comes from HRMS, which applies the Income Tax Slab **"Tanzania PAYE 2025"**. Tanzania is fully implemented, but read [PAYE uses monthly bands as annual bands](#paye-uses-monthly-bands-as-annual-bands) before you trust any PAYE figure.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / Threshold | Settings field |
|---|---|---|---|---|
| NSSF Employee TZ | Employee | Gross pay | 10% | `nssf_employee_rate` |
| NSSF Employer TZ | Employer only | Gross pay | 10% | `nssf_employer_rate` |
| SDL | Employer only | Gross pay | 3.5% | `sdl_rate` |
| WCF | Employer only | Gross pay | 0.5% | `wcf_rate` |
| PAYE TZ | Employee | Gross − NSSF Employee TZ (HRMS, annualised) | Income Tax Slab bands | Income Tax Slab "Tanzania PAYE 2025" (not `paye_bands`) |

NSSF Employee TZ has **Exempted From Income Tax** ticked. SDL and WCF are Employer Contribution components and do not reduce net pay. Tanzania must also be enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

## Settings

**Tanzania Payroll Settings** (`issingle: 1`).

![Tanzania Payroll Settings form](../images/tanzania-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rates effective date |
| Enabled | `enabled` | Check | 1 | Has no effect: no code reads it. The switch is the **Tanzania** check (`enable_tanzania`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| Employee Rate | `nssf_employee_rate` | Percent | 10 | NSSF employee contribution rate on gross pay |
| Employer Rate | `nssf_employer_rate` | Percent | 10 | NSSF employer contribution rate on gross pay |
| SDL Rate | `sdl_rate` | Percent | 3.5 | Skills Development Levy rate on gross pay |
| WCF Rate | `wcf_rate` | Percent | 0.5 | Workers Compensation Fund rate on gross pay |
| PAYE Bands | `paye_bands` | Table → Tanzania PAYE Band | See below | Progressive monthly PAYE bands (TZS). **Not read by the calculator**; for reference only |

**PAYE Bands child table (Tanzania PAYE Band):**

| # | From Amount (TZS) | To Amount (TZS) | Rate |
|---|---|---|---|
| 1 | 0 | 270,000 | 0% |
| 2 | 270,001 | 520,000 | 8% |
| 3 | 520,001 | 760,000 | 20% |
| 4 | 760,001 | 1,000,000 | 25% |
| 5 | 1,000,001 | 0 (unlimited) | 30% |

## How PAYE is computed

`TanzaniaCalculator.compute()` (`calculators/tanzania.py:9-30`) has no PAYE line (comment at line 29). **PAYE TZ** has **Variable Based On Taxable Salary** ticked, so HRMS works it out from the slab on the Salary Structure Assignment:

1. Annual taxable income = (gross − NSSF Employee TZ) projected over the payroll year.
2. Each slab band contributes (upper − from + 1) × rate on that **annual** figure.
3. Monthly PAYE = (annual tax − PAYE already deducted this year) ÷ remaining payroll periods.

The slab created by setup holds the **monthly** bands (0–270,000, 270,001–520,000, …), and HRMS reads them as annual. On this site the slab is still a draft (docstatus 0), but submitted assignments use it.

## Worked examples

Settings in force (live): NSSF 10% / 10%, SDL 3.5%, WCF 0.5%. Contribution lines come from `payroll_africa.api.calculate_deductions` (country `Tanzania`) on this site. "PAYE (HRMS)" is the slab formula above for a January slip; the TZS 400,000 case matches the real January 2026 slip (93,666.67). "PAYE (monthly bands)" is a hand calculation that uses the stored monthly band boundaries as written (each band's width is `to − from`, where `from` is the previous `to` + 1). It can therefore sit a fraction of a shilling per band below a calculation with exact band widths. **It is not produced anywhere in the app.**

| Line (TZS) | Gross 400,000 | Gross 800,000 | Gross 2,000,000 |
|---|---|---|---|
| NSSF Employee TZ | 40,000.00 | 80,000.00 | 200,000.00 |
| Employee total (calculator) | 40,000.00 | 80,000.00 | 200,000.00 |
| NSSF Employer TZ | 40,000.00 | 80,000.00 | 200,000.00 |
| SDL | 14,000.00 | 28,000.00 | 70,000.00 |
| WCF | 2,000.00 | 4,000.00 | 10,000.00 |
| Employer total (calculator) | 56,000.00 | 112,000.00 | 280,000.00 |
| Monthly taxable income | 360,000 | 720,000 | 1,800,000 |
| PAYE TZ (HRMS, January slip) | 93,666.67 | 201,666.67 | 525,666.67 |
| PAYE (monthly bands, hand calculation) | 7,199.92 | 59,999.72 | 367,999.17 |

### Real salary slip

A submitted March 2026 slip (2026-03-01 to 2026-03-31) for a demo employee on "Demo Payroll - Tanzania" with the slab "Tanzania PAYE 2025", gross TZS 400,000:

![Tanzania salary slip: earnings and deductions](../images/tanzania-02-salary-slip.png)

| Line | Slip | Calculator / formula | Match |
|---|---|---|---|
| NSSF Employee TZ | 40,000.00 | 40,000.00 | Yes |
| NSSF Employer TZ | 40,000.00 | 40,000.00 | Yes |
| SDL | 14,000.00 | 14,000.00 | Yes |
| WCF | 2,000.00 | 2,000.00 | Yes |
| PAYE TZ | 92,233.33 | HRMS: (1,016,000 projected annual tax − 93,666.67 deducted in January) ÷ 10 remaining periods = 92,233.33 | Yes for HRMS. The employee has no February slip, so the projection covers 11 months. The monthly-band figure would be 7,199.92 |
| Total Deduction | 132,233.33 | 40,000 + 92,233.33 | Yes (employer lines are not counted) |

## Salary structure and components created by setup

`setup_tanzania()` (`setup.py:687`) creates the settings, the components below, the slab "Tanzania PAYE 2025" (TZS, the five bands above) and the structure **"Tanzania Payroll Template"** (TZS). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PAYE TZ | PAYETZ | Deduction | No | Yes |
| NSSF Employee TZ | NSSFeTZ | Deduction | Yes | No |
| NSSF Employer TZ | NSSFrTZ | Employer Contribution | No | No |
| SDL | SDL | Employer Contribution | No | No |
| WCF | WCF | Employer Contribution | No | No |

## Reports

- [NSSF Tanzania Remittance](../reports/nssf-tanzania-remittance.md)
- [TRA Employment Taxes](../reports/tra-employment-taxes.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### PAYE uses monthly bands as annual bands

- **Where:** `setup.py` `_create_tanzania_income_tax_slab`.
- **Expected:** monthly bands applied to monthly taxable pay: 7,199.92 at gross 400,000.
- **Actual:** HRMS applies them to annual pay: 93,666.67 (January) / 92,233.33 (March slip).
- **Workaround:** multiply every slab band by 12.

### `paye_bands` unused

- **Where:** `tanzania.py:29`.
- **Detail:** editing **PAYE Bands** on the settings form has no effect. Only the Income Tax Slab matters.

### No SDL exemption or headcount threshold

- **Where:** `tanzania.py:21-23`.
- **Detail:** SDL is always gross × `sdl_rate` for every employee. To switch it off, set **SDL Rate** to 0.

> **Unverified:** current statutory SDL rate and eligibility rules were not checked against a TRA source.

### Setup never refreshes rates

- **Detail:** like the other settings creators, `_create_tanzania_settings()` exits early once PAYE bands exist.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Kenya](kenya.md), [Uganda](uganda.md)
