---
title: Tanzania
order: 490
---

Tanzania pays in TZS (Tanzanian Shilling). The Tanzania calculator works out NSSF, the Skills Development Levy (SDL) and the Workers Compensation Fund (WCF). PAYE comes from HRMS, which applies the Income Tax Slab **"Tanzania PAYE 2025"**. Tanzania is fully implemented.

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
| Enabled (informational) | `enabled` | Check | 1 | No effect: no code reads it. The switch is the **Tanzania** check (`enable_tanzania`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| Employee Rate | `nssf_employee_rate` | Percent | 10 | NSSF employee contribution rate on gross pay |
| Employer Rate | `nssf_employer_rate` | Percent | 10 | NSSF employer contribution rate on gross pay |
| SDL Rate | `sdl_rate` | Percent | 3.5 | Skills Development Levy rate on gross pay |
| WCF Rate | `wcf_rate` | Percent | 0.5 | Workers Compensation Fund rate on gross pay |
| PAYE Bands | `paye_bands` | Table → Tanzania PAYE Band | See below | Monthly PAYE bands (TZS) — for reference only. The Income Tax Slab "Tanzania PAYE 2025" (used by HRMS) holds annual equivalents (each boundary × 12). The table in Tanzania Payroll Settings is never read by the calculator or HRMS. |

**PAYE Bands child table (Tanzania PAYE Band):**

| # | From Amount (TZS) | To Amount (TZS) | Rate |
|---|---|---|---|
| 1 | 0 | 270,000 | 0% |
| 2 | 270,001 | 520,000 | 8% |
| 3 | 520,001 | 760,000 | 20% |
| 4 | 760,001 | 1,000,000 | 25% |
| 5 | 1,000,001 | 0 (unlimited) | 30% |

## How PAYE is computed

`TanzaniaCalculator.compute()` (`calculators/tanzania.py:9-30`) has no PAYE line. **PAYE TZ** has **Variable Based On Taxable Salary** ticked, so HRMS works it out from the Income Tax Slab "Tanzania PAYE 2025":

1. Annual taxable income = (gross − NSSF Employee TZ) × 12 (January projection).
2. Apply the annual slab bands (0–3,240,000 @ 0%; 3,240,001–6,240,000 @ 8%; 6,240,001–9,120,000 @ 20%; 9,120,001–12,000,000 @ 25%; 12,000,001+ @ 30%).
3. Monthly PAYE = (annual tax − PAYE already deducted) ÷ remaining payroll periods. When all months' slips are present, every month gets annual tax ÷ 12.

The slab was originally created with monthly boundaries by `setup_tanzania()`. The `fix_east_africa_annual_slabs` patch (`patches.txt`) updated each boundary to annual values (×12). New installs receive the annual slab directly from `setup.py`.

## Worked examples

Settings in force (live): NSSF 10% / 10%, SDL 3.5%, WCF 0.5%. Contribution lines come from `TanzaniaCalculator` directly. PAYE is the annual-slab result for an uninterrupted year (all months 7,200, 60,000, or 368,000 respectively).

| Line (TZS) | Gross 400,000 | Gross 800,000 | Gross 2,000,000 |
|---|---|---|---|
| NSSF Employee TZ | 40,000.00 | 80,000.00 | 200,000.00 |
| NSSF Employer TZ | 40,000.00 | 80,000.00 | 200,000.00 |
| SDL | 14,000.00 | 28,000.00 | 70,000.00 |
| WCF | 2,000.00 | 4,000.00 | 10,000.00 |
| Annual taxable income | 4,320,000 | 8,640,000 | 21,600,000 |
| Annual PAYE | 86,400 | 720,000 | 4,416,000 |
| Monthly PAYE TZ | 7,200.00 | 60,000.00 | 368,000.00 |
| Employee total (incl. PAYE) | 47,200.00 | 140,000.00 | 568,000.00 |

### Salary slip verification

The screenshot below shows a January 2026 draft salary slip for an employee on the **Demo Payroll - Tanzania** structure (gross TZS 400,000):

![Tanzania salary slip: earnings and deductions](../images/tanzania-02-salary-slip.png)

| Line | Amount (TZS) |
|---|---|
| NSSF Employee TZ | 40,000.00 |
| PAYE TZ | 7,200.00 |
| Total Deduction | 47,200.00 |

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

### Income Tax Slab "Tanzania PAYE 2025" was initially misconfigured

- **Where:** `setup.py` `_create_tanzania_income_tax_slab` before the `fix_east_africa_annual_slabs` patch.
- **Fixed:** the patch updated each boundary to its annual equivalent (× 12). On new installs `setup.py` creates the correct annual slab directly.
- **Residual:** the `paye_bands` table in Tanzania Payroll Settings still holds the original monthly values; it is never read by HRMS or the calculator, so this causes no calculation error.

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
