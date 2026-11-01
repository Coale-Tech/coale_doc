---
title: Kenya
order: 260
---

Kenya pays in KES (Kenyan Shilling). The Kenya calculator works out the two-tier NSSF pension contribution, SHIF (Social Health Insurance Fund), the Affordable Housing Levy, NITA **and PAYE**. PAYE is computed from the monthly `paye_bands` table with a personal-relief credit; the result overwrites whatever HRMS projects from the Income Tax Slab. Kenya is fully implemented.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / cap | Settings fields |
|---|---|---|---|---|
| NSSF Employee | Employee | Gross pay, two tiers | Tier I: 6% of gross up to KES 9,000, capped at KES 540. Tier II: 6% of gross above KES 9,000, capped at KES 5,940 | `nssf_tier1_rate`, `nssf_tier1_upper_limit`, `nssf_tier1_cap`, `nssf_tier2_rate`, `nssf_tier2_cap` |
| NSSF Employer | Employer | Same as employee | Same amount as the employee share | same |
| SHIF | Employee | Gross pay | 2.75%, minimum KES 300 | `shif_rate`, `shif_minimum` |
| Housing Levy | Employee | Gross pay | 1.5% | `ahl_employee_rate` |
| Employer Housing Levy | Employer | Gross pay | 1.5% | `ahl_employer_rate` |
| NITA | Employer | Flat | KES 50 per employee per month | `nita_amount` |
| PAYE | Employee | Gross minus NSSF, SHIF and Housing Levy | Monthly progressive bands minus personal relief credit | `paye_bands`, `personal_relief` |

NSSF Employee, SHIF and Housing Levy have **Exempted From Income Tax** ticked. They are also subtracted from gross before the calculator computes PAYE. Employer components go into the employer contributions table when the Salary Slip has one; otherwise they appear as statistical deductions that do not change net pay (`engine/salary_slip.py:83-121`).

## Settings

Go to **Kenya Payroll Settings** (`/desk/kenya-payroll-settings`). It is a Single DocType, so there is one record per site. The country only calculates when Kenya is enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`).

![Kenya Payroll Settings: effective date, PAYE fields and PAYE Bands](../images/kenya-01-settings.png)

![Kenya Payroll Settings: NSSF, SHIF, Housing Levy and NITA sections](../images/kenya-02-settings-contributions.png)

| Label | Fieldname | Type | JSON default | Live value | Used by calculator? |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 01-01-2025 | No (informational) |
| Enabled (informational) | `enabled` | Check | 1 | 1 | No: the switch is **Kenya** (`enable_kenya`) in Payroll Africa Settings |
| Monthly Personal Relief | `personal_relief` | Currency | 2400 | 2,400 | **Yes**: subtracted from monthly tax as a credit |
| Insurance Relief Rate | `insurance_relief_rate` | Percent | 15 | 15 | No |
| Insurance Relief Cap | `insurance_relief_cap` | Currency | 5000 | 5,000 | No |
| PAYE Bands | `paye_bands` | Table (Kenya PAYE Band) | none | 5 rows (below) | **Yes**: monthly KRA bands read by `_compute_paye` |
| Tier I Rate | `nssf_tier1_rate` | Percent | 6 | 6 | Yes |
| Tier I Cap | `nssf_tier1_cap` | Currency | 540 | 540 | Yes: maximum Tier I contribution |
| Lower Earnings Limit | `nssf_tier1_upper_limit` | Currency | 9000 | 9,000 | Yes: Tier I earnings ceiling (LEL) |
| Tier II Rate | `nssf_tier2_rate` | Percent | 6 | 6 | Yes |
| Tier II Contribution Cap (KES) | `nssf_tier2_cap` | Currency | 5940 | 5,940 | Yes: maximum Tier II contribution |
| SHIF Rate | `shif_rate` | Percent | 2.75 | 2.75 | Yes |
| SHIF Minimum | `shif_minimum` | Currency | 300 | 300 | Yes |
| Employee Rate | `ahl_employee_rate` | Percent | 1.5 | 1.5 | Yes |
| Employer Rate | `ahl_employer_rate` | Percent | 1.5 | 1.5 | Yes |
| NITA Amount | `nita_amount` | Currency | 50 | 50 | Yes (skipped when 0) |

NSSF rates on this site (540 / 9,000 / 5,940) reflect NSSF Act 2013 Year 4, effective February 2026. The `fix_kenya_nssf_settings` patch (`patches.txt`) updated existing sites; re-running `setup_kenya()` will not update rates once PAYE bands already exist.

**PAYE Bands (child table Kenya PAYE Band)**: From Amount, To Amount, Rate (%). A To Amount of 0 means no upper limit. These are **monthly** KRA bands; the calculator applies them monthly.

| # | From Amount | To Amount | Rate (%) |
|---|---|---|---|
| 1 | 0 | 24,000 | 10 |
| 2 | 24,001 | 32,333 | 25 |
| 3 | 32,334 | 500,000 | 30 |
| 4 | 500,001 | 800,000 | 32.5 |
| 5 | 800,001 | 0 | 35 |

The PAYE bands stored in **Kenya Payroll Settings** are monthly KES amounts. The **Income Tax Slab "Kenya PAYE 2025"** is created by setup but is not used at runtime; the Kenya calculator computes PAYE directly from the monthly `paye_bands`.

## How PAYE is computed

`KenyaCalculator.compute()` (`calculators/kenya.py:9-41`) returns NSSF, SHIF, Housing Levy, the employer lines, NITA **and PAYE**. `_compute_paye()` (`kenya.py:43-78`) computes it:

1. **Allowable deductions**: NSSF Employee + SHIF + Housing Levy (all exempt from income tax).
2. **Monthly taxable income** = gross − allowable deductions.
3. For each row of `paye_bands`, stop when taxable < From Amount. Otherwise:
   - `floor = max(From Amount − 1, 0)` (gap-free boundaries)
   - `band_ceiling = To Amount`, or taxable when To Amount is 0
   - `tax += (min(taxable, band_ceiling) − floor) × Rate`
4. **PAYE** = max(tax − `personal_relief`, 0). The relief is a **credit** (KES 2,400), subtracted after bands.

The engine then writes this PAYE amount directly onto the salary slip, overriding the HRMS slab projection (`engine/salary_slip.py:94-99`).

## Worked examples

Settings in force: NSSF 6% / LEL 9,000 / Tier I cap 540 / Tier II cap 5,940; SHIF 2.75%, minimum 300; AHL 1.5% + 1.5%; NITA 50; personal relief 2,400. All figures derived from `KenyaCalculator` directly.

| Line (KES) | Gross 30,000 | Gross 60,000 | Gross 150,000 |
|---|---|---|---|
| NSSF Employee | 1,800.00 | 3,600.00 | 6,480.00 |
| SHIF | 825.00 | 1,650.00 | 4,125.00 |
| Housing Levy | 450.00 | 900.00 | 2,250.00 |
| Allowable deductions | 3,075.00 | 6,150.00 | 12,855.00 |
| Monthly taxable income | 26,925.00 | 53,850.00 | 137,145.00 |
| Band tax before relief | 3,131.25 | 10,938.35 | 35,926.85 |
| PAYE (after 2,400 relief) | 731.25 | 8,538.35 | 33,526.85 |
| Employee total (incl. PAYE) | 3,806.25 | 14,688.35 | 46,381.85 |
| NSSF Employer | 1,800.00 | 3,600.00 | 6,480.00 |
| Employer Housing Levy | 450.00 | 900.00 | 2,250.00 |
| NITA | 50.00 | 50.00 | 50.00 |
| Employer total | 2,300.00 | 4,550.00 | 8,780.00 |

**NSSF at gross 30,000 (Year 4):** Tier I = min(30,000, 9,000) × 6% = 540 (at cap). Tier II = (30,000 − 9,000) × 6% = 1,260 (below cap 5,940). Total 1,800.

**NSSF at gross 150,000 (Year 4):** Tier I = 540 (cap). Tier II = (150,000 − 9,000) × 6% = 8,460, capped at 5,940. Total 6,480.

**PAYE at gross 150,000, step by step:** taxable 137,145.
- Band 0–24,000: floor = 0, in_band = 24,000 × 10% = 2,400
- Band 24,001–32,333: floor = 24,000, in_band = 8,333 × 25% = 2,083.25
- Band 32,334–500,000: floor = 32,333, in_band = 104,812 × 30% = 31,443.60
- Tax before relief = 35,926.85; after 2,400 credit = **33,526.85**

### Draft salary slip (April 2026)

The screenshots below show a fresh **draft** slip created for documentation. Submitted February 2026 slips reflect pre-fix rates; use a March/April 2026 draft to verify current behaviour.

![Kenya salary slip: details section](../images/kenya-salary-slip-01-submitted.png)

![Kenya salary slip: earnings and deductions](../images/kenya-salary-slip-02-deductions.png)

| Line | Slip | Calculator | Match |
|---|---|---|---|
| NSSF Employee | 6,480.00 | 6,480.00 | Yes |
| SHIF | 4,125.00 | 4,125.00 | Yes |
| Housing Levy | 2,250.00 | 2,250.00 | Yes |
| PAYE | 33,526.85 | 33,526.85 | Yes |
| NSSF Employer / Employer Housing Levy / NITA | 6,480 / 2,250 / 50 | same | Yes |

## Salary structure and components created by setup

`setup_kenya()` (`setup.py:430-438`) creates the settings, the components, the slab "Kenya PAYE 2025" (KES, monthly bands, submitted — exists for reference but is not used at runtime), and a salary structure **"Kenya Payroll Template"** (KES). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PAYE | PAYE | Deduction | No | No (computed by calculator, not by HRMS slab) |
| NSSF Employee | NSSFe | Deduction | Yes | No |
| NSSF Employer | NSSFr | Employer Contribution | No | No |
| SHIF | SHIF | Deduction | Yes | No |
| Housing Levy | AHL | Deduction | Yes | No |
| Employer Housing Levy | AHLr | Employer Contribution | No | No |
| NITA | NITA | Employer Contribution | No | No |

## Reports

- [P10 Monthly Tax Return](../reports/p10-monthly-tax-return.md)
- [P9A Tax Deduction Card](../reports/p9a-tax-deduction-card.md)
- [NSSF Remittance](../reports/nssf-remittance.md)
- [SHIF Remittance](../reports/shif-remittance.md)
- [Housing Levy Return](../reports/housing-levy-return.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md), [Cost to Company](../reports/cost-to-company.md)

## Edge cases and known limitations

### Gross pay is the only base

- **Where:** `calculators/base.py`.
- **Detail:** NSSF, SHIF and AHL are all worked out on `gross_pay`. Non-cash benefits or allowances that should be excluded from a contribution must not be included in gross.

### HRMS Income Tax Breakup tab shows slab values, not calculator PAYE

- **Where:** `engine/salary_slip.py:94-99`.
- **Detail:** the engine sets the PAYE row amount from the calculator after HRMS may have already projected a slab value. If a slab is linked on the Salary Structure Assignment, the **Income Tax Breakup** tab will continue to reflect that slab's projection, not the monthly calculator value. The posted deduction amount is correct; only the breakup tab display may differ.

### Insurance relief not implemented

- **Where:** `insurance_relief_rate`, `insurance_relief_cap` in Kenya Payroll Settings.
- **Detail:** these fields are stored on the settings form but are not read by the calculator. Insurance premium relief (section 31C ITA) must be applied manually.

### Setup never refreshes rates

- **Where:** `setup.py:444`.
- **Detail:** once PAYE bands exist, `_create_kenya_settings()` returns early. New statutory rates (NSSF, SHIF, etc.) must be updated by hand or via a new patch.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Uganda](uganda.md), [Tanzania](tanzania.md), [Rwanda](rwanda.md), [Burundi](burundi.md)
