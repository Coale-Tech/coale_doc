---
title: Kenya
order: 260
---

Kenya pays in KES (Kenyan Shilling). The Kenya calculator works out the two-tier NSSF pension contribution, SHIF (Social Health Insurance Fund), the Affordable Housing Levy and NITA. It does **not** work out PAYE. PAYE comes from HRMS, which applies the Income Tax Slab **"Kenya PAYE 2025"** linked on the employee's Salary Structure Assignment. Kenya is fully implemented, but read [PAYE uses monthly bands as annual bands](#paye-uses-monthly-bands-as-annual-bands) before you trust any PAYE figure.

## Statutory deductions

| Salary Component | Payer | Basis | Live rate / cap (this site) | Settings fields |
|---|---|---|---|---|
| NSSF Employee | Employee | Gross pay, in two tiers | Tier I: 6% of gross up to KES 18,000, capped at KES 1,080. Tier II: 6% of gross above KES 18,000, capped at KES 1,080 | `nssf_tier1_rate`, `nssf_tier1_upper_limit`, `nssf_tier1_cap`, `nssf_tier2_rate`, `nssf_tier2_cap` |
| NSSF Employer | Employer | Same as employee | Same amount as the employee share | same |
| SHIF | Employee | Gross pay | 2.75%, minimum KES 300 | `shif_rate`, `shif_minimum` |
| Housing Levy | Employee | Gross pay | 1.5% | `ahl_employee_rate` |
| Employer Housing Levy | Employer | Gross pay | 1.5% | `ahl_employer_rate` |
| NITA | Employer | Flat amount | KES 50 per employee per month | `nita_amount` |
| PAYE | Employee | Taxable income (gross minus the tax-exempt deductions above) | Income Tax Slab bands, computed by HRMS | Income Tax Slab "Kenya PAYE 2025" |

NSSF Employee, SHIF and Housing Levy have **Exempted From Income Tax** ticked, so HRMS subtracts them before it works out PAYE. Employer components go into the employer contributions table when the Salary Slip has one. Otherwise they are added to Deductions as statistical rows that do not change net pay (`engine/salary_slip.py:83-121`).

## Settings

Go to **Kenya Payroll Settings** (`/desk/kenya-payroll-settings`). It is a Single DocType, so there is one record per site. The country only calculates when this form is enabled **and** Kenya is enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`).

![Kenya Payroll Settings: effective date, PAYE fields and PAYE Bands](../images/kenya-01-settings.png)

![Kenya Payroll Settings: NSSF, SHIF, Housing Levy and NITA sections](../images/kenya-02-settings-contributions.png)

| Label | Fieldname | Type | JSON default | Live value | Used by calculator? |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 01-01-2025 | No (informational) |
| Enabled | `enabled` | Check | 1 | 1 | **No**: no code reads it. The switch is the **Kenya** check (`enable_kenya`) in Payroll Africa Settings |
| Monthly Personal Relief | `personal_relief` | Currency | 2400 | 2,400 | No: only in the unused `_compute_paye` |
| Insurance Relief Rate | `insurance_relief_rate` | Percent | 15 | 15 | No |
| Insurance Relief Cap | `insurance_relief_cap` | Currency | 5000 | 5,000 | No |
| PAYE Bands | `paye_bands` | Table (Kenya PAYE Band) | none | 5 rows (below) | No: only in the unused `_compute_paye` |
| Tier I Rate | `nssf_tier1_rate` | Percent | 6 | 6 | Yes |
| Tier I Cap | `nssf_tier1_cap` | Currency | 480 | 1,080 | Yes: maximum Tier I **contribution** |
| Lower Earnings Limit | `nssf_tier1_upper_limit` | Currency | 8000 | 18,000 | Yes: Tier I earnings ceiling (LEL) |
| Tier II Rate | `nssf_tier2_rate` | Percent | 6 | 6 | Yes |
| Upper Earnings Limit | `nssf_tier2_cap` | Currency | 72000 | 1,080 | Yes: maximum Tier II **contribution**, despite the label |
| SHIF Rate | `shif_rate` | Percent | 2.75 | 2.75 | Yes |
| SHIF Minimum | `shif_minimum` | Currency | 300 | 300 | Yes |
| Employee Rate | `ahl_employee_rate` | Percent | 1.5 | 1.5 | Yes |
| Employer Rate | `ahl_employer_rate` | Percent | 1.5 | 1.5 | Yes |
| NITA Amount | `nita_amount` | Currency | 50 | 50 | Yes (skipped when 0) |

The NSSF values on this site (1,080 / 18,000 / 1,080) match neither the JSON defaults nor what `setup_kenya()` writes (Tier I cap 540, LEL 9,000, Tier II cap 5,940; `setup.py:455-459`). `_create_kenya_settings()` returns early when PAYE bands already exist (`setup.py:444-445`), so re-running setup never updates rates. **Keep NSSF rates up to date on this form yourself.**

**PAYE Bands (child table Kenya PAYE Band)**: From Amount, To Amount, Rate (%). A To Amount of 0 means no upper limit.

| # | From Amount | To Amount | Rate (%) |
|---|---|---|---|
| 1 | 0 | 24,000 | 10 |
| 2 | 24,001 | 32,333 | 25 |
| 3 | 32,334 | 500,000 | 30 |
| 4 | 500,001 | 800,000 | 32.5 |
| 5 | 800,001 | 0 | 35 |

## How PAYE is computed

`KenyaCalculator.compute()` (`calculators/kenya.py:9-41`) returns NSSF, SHIF, Housing Levy, the employer lines and NITA. It has no PAYE line (see the comment at `kenya.py:27-29`). The **PAYE** component has **Variable Based On Taxable Salary** ticked, so standard HRMS works it out from the Income Tax Slab on the Salary Structure Assignment:

1. Annual taxable income = (gross − NSSF Employee − SHIF − Housing Levy) × 12, projected over the payroll year.
2. HRMS applies the slab bands to that **annual** figure. Each band contributes (upper − from + 1) × rate.
3. Monthly PAYE = (annual tax − PAYE already deducted this year) ÷ remaining payroll periods.

The "Kenya PAYE 2025" slab created by setup (`setup.py:570-583`, via `_create_income_tax_slab` at `setup.py:233-260`) holds the **monthly** bands (0–24,000, 24,001–32,333, …). It also has one **Other Taxes and Charges** row, "Personal Relief", with Percent 0 and Flat Amount −2,400. HRMS reads the bands as annual. The relief row did not reduce the tax on the real January 2026 slip: total income tax 556,436.45 equals the band tax with no relief. As a result, most annual income falls in the 35% band. `KenyaCalculator._compute_paye()` (`kenya.py:43-73`) applies the bands monthly and subtracts personal relief, but nothing calls it. On this site the slab is still a **draft** (docstatus 0), yet the submitted Salary Structure Assignments use it.

## Worked examples

Settings in force (live): NSSF 6% / LEL 18,000 / Tier I cap 1,080 / Tier II cap 1,080; SHIF 2.75%, minimum 300; AHL 1.5% + 1.5%; NITA 50. Statutory lines come from `payroll_africa.api.calculate_deductions` (country `Kenya`) on this site. "PAYE (HRMS)" uses the HRMS slab formula above for a January slip; the KES 150,000 case matches the real January 2026 slip to the cent. "PAYE (monthly bands)" is a hand calculation of what `_compute_paye` would return. **It is not posted anywhere.**

| Line (KES) | Gross 30,000 | Gross 60,000 | Gross 150,000 |
|---|---|---|---|
| NSSF Employee | 1,800.00 | 2,160.00 | 2,160.00 |
| SHIF | 825.00 | 1,650.00 | 4,125.00 |
| Housing Levy | 450.00 | 900.00 | 2,250.00 |
| Employee total (calculator) | 3,075.00 | 4,710.00 | 8,535.00 |
| NSSF Employer | 1,800.00 | 2,160.00 | 2,160.00 |
| Employer Housing Levy | 450.00 | 900.00 | 2,250.00 |
| NITA | 50.00 | 50.00 | 50.00 |
| Employer total (calculator) | 2,300.00 | 3,110.00 | 4,460.00 |
| Monthly taxable income | 26,925.00 | 55,290.00 | 141,465.00 |
| PAYE (HRMS, January slip) | 7,642.79 | 16,492.87 | 46,369.70 |
| PAYE (monthly bands, `_compute_paye` formula) | 731.00 | 8,969.80 | 34,822.30 |
| PAYE (monthly bands, exact band widths) | 731.25 | 8,970.35 | 34,822.85 |

The two monthly-band rows differ by the off-by-one at band boundaries described under edge cases: `_compute_paye` measures bands as `to − from` with `from` = 24,001, so it loses one shilling of width per band.

NSSF at KES 30,000: Tier I = min(18,000 × 6%, 1,080) = 1,080. Tier II = min(12,000 × 6%, 1,080) = 720. Total 1,800. From KES 36,000 upward both tiers hit their caps, which gives 2,160.

### Real salary slip

A submitted February 2026 slip for a demo employee on the "Demo Payroll - Kenya" structure, with gross KES 150,000:

![Kenya salary slip: details](../images/kenya-salary-slip-01-submitted.png)

![Kenya salary slip: earnings and deductions](../images/kenya-salary-slip-02-deductions.png)

| Line | Slip | Calculator / formula | Match |
|---|---|---|---|
| NSSF Employee | 2,160.00 | 2,160.00 | Yes |
| SHIF | 4,125.00 | 4,125.00 | Yes |
| Housing Levy | 2,250.00 | 2,250.00 | Yes |
| NSSF Employer / Employer Housing Levy / NITA | 2,160 / 2,250 / 50 | same | Yes |
| PAYE | 46,369.70 | HRMS slab 46,369.70; monthly bands 34,822.85 | Yes for HRMS; overstated by 11,546.85 against the monthly bands |
| Total Deduction | 54,904.70 | 8,535 + 46,369.70 | Yes |

## Salary structure and components created by setup

`setup_kenya()` (`setup.py:430-438`) creates the settings, the components, the slab "Kenya PAYE 2025" (KES) and a salary structure **"Kenya Payroll Template"** (KES). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PAYE | PAYE | Deduction | No | Yes |
| NSSF Employee | NSSFe | Deduction | Yes | No |
| NSSF Employer | NSSFr | Employer Contribution | No | No |
| SHIF | SHIF | Deduction | Yes | No |
| Housing Levy | AHL | Deduction | Yes | No |
| Employer Housing Levy | AHLr | Employer Contribution | No | No |
| NITA | NITA | Employer Contribution | No | No |

The demo data uses its own structure, "Demo Payroll - Kenya". The engine works with any structure: if a returned component has no row yet, it adds one, provided the Salary Component exists (`engine/salary_slip.py:101-106`). Otherwise it logs "Payroll Africa: Missing Salary Component" in Error Log.

## Reports

- [P10 Monthly Tax Return](../reports/p10-monthly-tax-return.md)
- [P9A Tax Deduction Card](../reports/p9a-tax-deduction-card.md)
- [NSSF Remittance](../reports/nssf-remittance.md)
- [SHIF Remittance](../reports/shif-remittance.md)
- [Housing Levy Return](../reports/housing-levy-return.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md), [Cost to Company](../reports/cost-to-company.md)

## Edge cases and known limitations

### PAYE uses monthly bands as annual bands

- **Where:** `setup.py` `_create_kenya_income_tax_slab`.
- **Expected:** monthly bands applied to monthly taxable pay, minus KES 2,400 relief. That gives KES 34,822.85 at gross 150,000 (34,822.30 with the code's off-by-one).
- **Actual:** HRMS treats the slab as annual and applies no relief, giving KES 46,369.70.
- **Workaround:** edit the slab so each band is ×12 (0–288,000, 288,001–387,996, …) and add the relief yourself. Or have PAYE come from the calculator.

### Personal relief is silently dropped

- **Where:** `setup.py:252-257`.
- **Expected:** the slab's "Personal Relief" row takes KES 2,400 off PAYE each month.
- **Actual:** the row is written with `percent: 0` and `flat_amount: -2400`, but HRMS **Income Tax Slab Other Charges** has no `flat_amount` field (its fields are `description`, `percent`, `min_taxable_income` and `max_taxable_income`). Only a 0% charge is stored, so no relief applies.

### "Upper Earnings Limit" is really a contribution cap

- **Where:** `nssf_tier2_cap`, `kenya.py:88,96`.
- **Detail:** the label and description call it a pensionable ceiling, but the code uses it as the maximum Tier II **contribution**. The JSON default of 72,000 therefore leaves Tier II effectively uncapped.

### Dead PAYE code and unused settings

- **Where:** `kenya.py:43-73`.
- **Detail:** `_compute_paye` is never called. `personal_relief`, `insurance_relief_rate`, `insurance_relief_cap` and `paye_bands` do nothing on a slip.

### Setup never refreshes rates

- **Where:** `setup.py:444`.
- **Detail:** once PAYE bands exist, setup skips the whole settings block. New statutory rates must be typed in by hand.

### Gross pay is the only base

- **Where:** `calculators/base.py`.
- **Detail:** NSSF, SHIF and AHL are all worked out on Salary Slip `gross_pay`. Non-cash benefits or allowances you want excluded must not be in gross.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Uganda](uganda.md), [Tanzania](tanzania.md), [Rwanda](rwanda.md), [Burundi](burundi.md)
