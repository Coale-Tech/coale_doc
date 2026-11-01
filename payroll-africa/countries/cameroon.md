---
title: Cameroon
order: 80
---

Cameroon is supported by `CameroonCalculator` (`calculators/cameroon.py`) and paid in Central African CFA francs (XAF). The calculator implements the full statutory set:

- CNPS pension, employee and employer, on pay capped at the CNPS ceiling.
- CNPS family allowances.
- Work-injury insurance by risk class.
- The CFC housing fund, employee and employer.
- The FNE employment fund.
- IRPP income tax with the 10% CAC surcharge.
- The banded CRTV audiovisual royalty and the taxe communale.

Setup seeds **Cameroon Payroll Settings** and creates all ten salary components the calculator emits. The site has no Cameroon company or employees, so the examples come from the calculator API.

The registry key is `Cameroon` (`engine/registry.py:28`), and the enable flag is `enable_cameroon` (`boot.py:31`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNPS Pension Employee | Employee | min(gross, ceiling) | 4.2%, ceiling 750,000/month | `cnps_pension_employee_rate`, `cnps_ceiling` |
| CNPS Pension Employer | Employer | min(gross, ceiling) | 4.2% | `cnps_pension_employer_rate`, `cnps_ceiling` |
| CNPS Family Allowances | Employer | min(gross, ceiling) | 7% | `family_allowances_rate` |
| Work Injury Insurance | Employer | Gross, uncapped | Class 1 = 1.75%, 2 = 2.5%, 3 = 5% (other values use 1.75%) | `work_injury_risk_class` |
| CFC Housing Employee | Employee | Gross, uncapped | 1% | `cfc_employee_rate` |
| CFC Housing Employer | Employer | Gross, uncapped | 1.5% | `cfc_employer_rate` |
| FNE Employment Fund | Employer | Gross, uncapped | 1% | `fne_rate` |
| PIT (IRPP) | Employee | Annual taxable income (see below) | Bands × (1 + CAC 10%); none if gross < 62,000 | `pit_bands`, `professional_abatement_rate`, `standard_deduction`, `pit_exemption_monthly`, `cac_surcharge_rate` |
| CRTV Royalty | Employee | Monthly gross band | 0 up to 1,000,000; then 500 … 13,000 | `crtv_bands` |
| Taxe Communale | Employee | Monthly gross band | 0 up to 500,000; then 500 … 2,520 | `taxe_communale_bands`, `taxe_communale_max` |

Employer-only rows are written to the slip's **Deductions** table as statistical rows that do not affect net pay (`engine/salary_slip.py:83-121`).

## Settings

**Cameroon Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/cameroon-payroll-settings`. The form is tall, so it is shown in two parts.

![Cameroon Payroll Settings: CNPS, PIT and the Cameroon Tax Bands table](../images/cameroon-01-settings-top.png)

![Cameroon Payroll Settings: CRTV Royalty Bands and Taxe Communale Bands](../images/cameroon-02-settings-bottom.png)

The form's Currency fields show the site default currency symbol (`Sh`). The values are in XAF.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | No code reads this field. The effective switch is **Payroll Africa Settings > Enable Cameroon** (`enable_cameroon`). |
| **CNPS** section | | | | | |
| CNPS Pension Employee | `cnps_pension_employee_rate` | Percent | 4.2 | 4.2 | — |
| CNPS Pension Employer | `cnps_pension_employer_rate` | Percent | 4.2 | 4.2 | — |
| CNPS Ceiling (XAF) | `cnps_ceiling` | Currency | 750000 | 750,000 | — |
| Family Allowances Rate | `family_allowances_rate` | Percent | 7 | 7 | — |
| Work Injury Risk Class (1-3) | `work_injury_risk_class` | Int | 1 | 1 | — |
| **PIT** section | | | | | |
| Professional Abatement | `professional_abatement_rate` | Percent | 30 | 30 | — |
| Standard Deduction (XAF) | `standard_deduction` | Currency | 500000 | 500,000 | — |
| PIT Exemption Monthly (XAF) | `pit_exemption_monthly` | Currency | 62000 | 62,000 | — |
| CAC Surcharge Rate | `cac_surcharge_rate` | Percent | 10 | 10 | — |
| CFC Housing Employee | `cfc_employee_rate` | Percent | 1 | 1 | — |
| CFC Housing Employer | `cfc_employer_rate` | Percent | 1.5 | 1.5 | — |
| FNE Employment Fund Rate | `fne_rate` | Percent | 1 | 1 | — |
| Maximum Taxe Communale (XAF) | `taxe_communale_max` | Currency | 2520 | 2,520 | Maximum Taxe Communale (XAF) |
| **Cameroon Tax Bands** section | | | | | |
| Cameroon Tax Bands | `pit_bands` | Table (Cameroon PIT Band) | — | 4 rows | — |
| **CRTV Royalty Bands** section | | | | | |
| CRTV Royalty Bands | `crtv_bands` | Table (Cameroon CRTV Band) | — | 8 rows | — |
| **Taxe Communale Bands** section | | | | | |
| Taxe Communale Bands | `taxe_communale_bands` | Table (Cameroon Taxe Communale Band) | — | 5 rows | — |

The band tables have these columns:

- **Cameroon PIT Band:** **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`).
- **Cameroon CRTV Band** and **Cameroon Taxe Communale Band:** **To Amount** (`to_amount`, Currency) and **Amount** (`amount`, Currency).

Seeded rows (`setup.py:2863-2892`) are identical on the live site.

**Cameroon Tax Bands** (annual XAF; the CAC surcharge is applied on top):

| From Amount | To Amount | Rate (%) | Effective with CAC 10% |
|---|---|---|---|
| 0 | 2,000,000 | 10 | 11% |
| 2,000,001 | 3,000,000 | 15 | 16.5% |
| 3,000,001 | 5,000,000 | 25 | 27.5% |
| 5,000,001 | 0 (no limit) | 35 | 38.5% |

**CRTV Royalty Bands** (monthly gross up to *To Amount* → fixed amount): 1,200,000 → 500; 1,500,000 → 1,000; 2,000,000 → 2,000; 3,000,000 → 3,000; 5,000,000 → 5,000; 7,000,000 → 7,000; 10,000,000 → 10,000; 0 → 13,000.

**Taxe Communale Bands**: 600,000 → 500; 800,000 → 1,000; 1,000,000 → 1,500; 1,500,000 → 2,000; 0 → 2,520.

## How income tax is computed

`_compute_pit(gross, cnps_employee)` (`calculators/cameroon.py:146-185`):

1. If monthly gross < `pit_exemption_monthly` (62,000), PIT is 0.
2. Annual gross = gross × 12. Subtract the annual CNPS pension employee contribution (capped base × 4.2% × 12).
3. Subtract the professional abatement: 30% of (annual gross − annual CNPS).
4. Subtract the `standard_deduction` (500,000).
5. Floor the result to the nearest 1,000 XAF.
6. `_apply_pit_bands` (`cameroon.py:187-214`) applies the **Cameroon Tax Bands** rows progressively, multiplying each band's tax by (1 + `cac_surcharge_rate`/100). If the table is empty, `_pit_hardcoded` (`cameroon.py:216-238`) uses the same four bands.
7. Monthly PIT = annual tax / 12. The PIT row is added only when PIT > 0.

CRTV (`cameroon.py:240-265`) and taxe communale (`cameroon.py:267-287`) return the **Amount** of the first band whose **To Amount** is ≥ gross. The last row (`to_amount` 0) never matches, so gross above the last finite band falls through to the hardcoded fallback. That fallback gives 13,000 for CRTV and `taxe_communale_max` for the taxe communale, so the result is still correct.

## Worked examples

These figures come from `payroll_africa.api.calculate_deductions(country="Cameroon", gross_pay=…)` on the site, with the live settings listed above (risk class 1).

| Gross (XAF) | 200,000 | 500,000 | 1,000,000 | 2,000,000 |
|---|---|---|---|---|
| CNPS Pension Employee | 8,400 | 21,000 | 31,500 (capped) | 31,500 (capped) |
| CNPS Pension Employer | 8,400 | 21,000 | 31,500 | 31,500 |
| CNPS Family Allowances | 14,000 | 35,000 | 52,500 | 52,500 |
| Work Injury Insurance | 3,500 | 8,750 | 17,500 | 35,000 |
| CFC Housing Employee | 2,000 | 5,000 | 10,000 | 20,000 |
| CFC Housing Employer | 3,000 | 7,500 | 15,000 | 30,000 |
| FNE Employment Fund | 2,000 | 5,000 | 10,000 | 20,000 |
| PIT | 10,165.83 | 44,068.71 | 162,456.18 | 431,956.15 |
| CRTV Royalty | — | — | — | 2,000 |
| Taxe Communale | — | — | 1,500 | 2,520 |
| **Employee total** | **20,565.83** | **70,068.71** | **205,456.18** | **487,976.15** |
| **Employer total** | **30,900** | **77,250** | **126,500** | **169,000** |
| **Net pay** | **179,434.17** | **429,931.29** | **794,543.82** | **1,512,023.85** |
| **Cost to company** | **230,900** | **577,250** | **1,126,500** | **2,169,000** |

The table below walks through the PIT calculation at 500,000.

| Step | Calculation | Result |
|---|---|---|
| Annual gross less CNPS | 6,000,000 − 252,000 | 5,748,000 |
| Professional abatement | 30% × 5,748,000 | 1,724,400 |
| Taxable before flooring | 5,748,000 − 1,724,400 − 500,000 | 3,523,600 |
| Taxable after flooring | floored to 1,000 | 3,523,000 |
| Band 1 | 2,000,000 × 10% | 200,000 |
| Band 2 | 999,999 × 15% | 149,999.85 |
| Band 3 | 522,999 × 25% | 130,749.75 |
| Band total | | 480,749.60 |
| With CAC | × 1.1 | 528,824.56 |
| Monthly PIT | ÷ 12 | **44,068.71** |

The 1-XAF gaps between seeded rows (`2,000,001`, `3,000,001`) explain the small difference from a straight 44,068.75.

At 2,000,000, the taxable annual income after flooring is 16,035,000. All income above 5,000,000 falls in the 35% band, which becomes 38.5% effective after the CAC surcharge. CRTV is 2,000 because gross falls in the 1,000,001–2,000,000 CRTV band, and the taxe communale is 2,520 (the maximum).

## Salary structure and components created by setup

`setup_cameroon()` (`setup.py:2838-2840`) calls `_create_cameroon_settings()` (which seeds all values above when `pit_bands` is empty) and `_create_cameroon_salary_components()` (which upserts all ten components: CNPS Pension Employee, CNPS Pension Employer, CNPS Family Allowances, Work Injury Insurance, CFC Housing Employee, CFC Housing Employer, FNE Employment Fund, PIT, CRTV Royalty and Taxe Communale). It creates no Income Tax Slab or salary structure.

Build a Cameroon salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Cameroon CNPS Remittance](../reports/cameroon-cnps-remittance.md)
- [Cameroon IRPP Return](../reports/cameroon-irpp-return.md)

## Edge cases and known limitations

1. **Work-injury rate on uncapped gross** (`cameroon.py:124-129`). Only the pension and family allowances use the CNPS ceiling; work injury is always gross × rate.
2. **Last CRTV and taxe communale rows never match** (`to_amount` 0; `cameroon.py:246-248,274-276`). The hardcoded fallback supplies the amount. Editing the last row's **Amount** has no effect; for the taxe communale, use `taxe_communale_max`.
3. **CRTV and taxe communale thresholds are hardcoded.** The `gross <= 1000000` (CRTV) and `gross <= 500000` (taxe communale) cut-offs are not in settings.
4. **PIT exemption is a cliff.** At gross 61,999 PIT is 0. At 62,000 the full formula applies, although the 500,000 standard deduction keeps PIT low at that level.
5. > **Unverified:** If a structure lists **PIT** as a deduction row, HRMS treats it as a tax component (`variable_based_on_taxable_salary` 1) and may raise "Income Tax Slab not set in Salary Structure Assignment" when the assignment has no slab. The engine overwrites the PIT amount afterwards. Not tested on this site.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Employer contributions](../workflows/employer-contributions.md)
- [Countries](README.md)
