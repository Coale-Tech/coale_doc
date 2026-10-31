---
title: Uganda
order: 520
---

Uganda pays in UGX (Ugandan Shilling). The Uganda calculator works out NSSF, Local Service Tax (LST) **and** PAYE itself. Its PAYE figure replaces the value HRMS works out from the Income Tax Slab. Uganda is fully implemented.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| NSSF Employee UG | Employee | Gross pay | 5% of gross | `nssf_employee_rate` |
| NSSF Employer UG | Employer only | Gross pay | 10% of gross | `nssf_employer_rate` |
| LST | Employee | Monthly gross | Annual LST ÷ 12. With no LST bands it uses the flat `lst_annual_amount`, which is 100,000 a year (8,333.33 a month) on this site | `lst_bands`; `lst_annual_amount` (no form field) |
| PAYE UG | Employee | Gross − NSSF Employee UG | Monthly bands from `paye_bands`, 0–40% | `paye_bands` |

NSSF Employee UG has **Exempted From Income Tax** ticked, and the calculator also subtracts it before PAYE. LST is not exempt and does not reduce PAYE. **[Payroll Africa Settings](../reference/payroll-africa-settings.md)** must have Uganda enabled as well.

## Settings

**Uganda Payroll Settings** (`issingle: 1`).

![Uganda Payroll Settings form](../images/uganda-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rates effective date |
| Enabled | `enabled` | Check | 1 | Has no effect: no code reads it. The switch is the **Uganda** check (`enable_uganda`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| Employee Rate | `nssf_employee_rate` | Percent | 5 | NSSF employee contribution rate (% of gross) |
| Employer Rate | `nssf_employer_rate` | Percent | 10 | NSSF employer contribution rate (% of gross) |
| LST Bands | `lst_bands` | Table → Uganda PAYE Band | (empty at install) | Graduated LST bands: From/To = monthly income range (UGX); Rate = **annual LST amount in UGX** (not a percentage). Evaluated highest-first; first matching band wins. |
| PAYE Bands | `paye_bands` | Table → Uganda PAYE Band | See below | Progressive monthly PAYE bands (UGX) |

**Note on LST Bands:** `lst_bands` reuses the `Uganda PAYE Band` child DocType. In LST rows, the **Rate (%)** column holds the **annual LST amount in UGX**, not a percentage (`uganda.py:32-51`). The bands are checked from the highest From Amount down, and the first band where monthly gross ≥ From Amount wins. If no band matches, LST is 0. If the table is empty, the calculator uses `lst_annual_amount`. `setup_uganda()` sets that attribute to 100000 (`setup.py:605`), but `uganda_payroll_settings.json` has no such field, so you cannot see or change it on the form. The live calculator returns LST 8,333.33, so the value 100,000 is in effect on this site. The LST Bands table is empty here (see screenshot).

**PAYE Bands child table (Uganda PAYE Band):**

| # | From Amount (UGX) | To Amount (UGX) | Rate |
|---|---|---|---|
| 1 | 0 | 235,000 | 0% |
| 2 | 235,001 | 335,000 | 10% |
| 3 | 335,001 | 410,000 | 20% |
| 4 | 410,001 | 10,000,000 | 30% |
| 5 | 10,000,001 | 0 (unlimited) | 40% |

## How PAYE is computed

`UgandaCalculator.compute()` (`calculators/uganda.py:9-30`) works out PAYE itself:

1. Taxable = gross − NSSF Employee UG.
2. For each band in `paye_bands`, in table order: stop when taxable ≤ From Amount. Otherwise tax += (min(taxable, To Amount, or taxable when To Amount is 0) − From Amount) × Rate.
3. No personal relief applies. The 0% first band acts as the tax-free threshold.

The component **PAYE UG** has **Variable Based On Taxable Salary** ticked, so HRMS first fills the row from the slab "Uganda PAYE 2025". The engine then overwrites the row amount with the calculator result (`engine/salary_slip.py:94-99`). The real slip below shows the calculator value, not the slab value.

Step 2 subtracts the band's From Amount (235,001, 335,001, …) rather than the previous To Amount, so 1 shilling per band boundary is never taxed. That is why the results end in .40 / .70.

## Worked examples

Settings in force (live): NSSF 5% / 10%; no LST bands, so the flat 100,000 a year applies; PAYE bands 0–235,000 @ 0, 235,001–335,000 @ 10, 335,001–410,000 @ 20, 410,001–10,000,000 @ 30, 10,000,001+ @ 40. All figures come from `payroll_africa.api.calculate_deductions` (country `Uganda`) on this site.

| Line (UGX) | Gross 500,000 | Gross 1,500,000 | Gross 12,000,000 |
|---|---|---|---|
| NSSF Employee UG | 25,000.00 | 75,000.00 | 600,000.00 |
| LST | 8,333.33 | 8,333.33 | 8,333.33 |
| Taxable for PAYE | 475,000 | 1,425,000 | 11,400,000 |
| PAYE UG | 44,499.40 | 329,499.40 | 3,461,999.00 |
| Employee total | 77,832.73 | 412,832.73 | 4,070,332.33 |
| Net pay | 422,167.27 | 1,087,167.27 | 7,929,667.67 |
| NSSF Employer UG | 50,000.00 | 150,000.00 | 1,200,000.00 |

Gross 1,500,000, step by step: (335,000 − 235,001) × 10% = 9,999.90; (410,000 − 335,001) × 20% = 14,999.80; (1,425,000 − 410,001) × 30% = 304,499.70. Total 329,499.40.

### Real salary slip

A submitted March 2026 slip (2026-03-01 to 2026-03-31) for a demo employee on "Demo Payroll - Uganda" with the slab "Uganda PAYE 2025", gross UGX 1,500,000:

![Uganda salary slip: earnings and deductions](../images/uganda-02-salary-slip.png)

| Line | Slip | Calculator | Match |
|---|---|---|---|
| PAYE UG | 329,499.40 | 329,499.40 | Yes |
| NSSF Employee UG | 75,000.00 | 75,000.00 | Yes |
| LST | 8,333.33 | 8,333.33 | Yes |
| NSSF Employer UG | 150,000.00 | 150,000.00 | Yes (not counted in Total Deduction) |
| Total Deduction | 412,832.73 | 412,832.73 | Yes |

## Salary structure and components created by setup

`setup_uganda()` (`setup.py:586-593`) creates the settings, the components below, the slab "Uganda PAYE 2025" (UGX, the same five bands, no relief) and the structure **"Uganda Payroll Template"** (UGX). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PAYE UG | PAYEUG | Deduction | No | Yes |
| NSSF Employee UG | NSSFeUG | Deduction | Yes | No |
| NSSF Employer UG | NSSFrUG | Employer Contribution | No | No |
| LST | LST | Deduction | No | No |

## Reports

- [NSSF Uganda Remittance](../reports/nssf-uganda-remittance.md)
- [URA PAYE Return](../reports/ura-paye-return.md)
- [LST Return](../reports/lst-return.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### LST every month

- **Where:** `uganda.py:18-20`.
- **Detail:** LST is always annual ÷ 12, deducted on every slip. There is no option to collect it over fewer months.

> **Unverified:** whether Uganda's statutory LST collection months differ from the app's even monthly spread was not checked against a primary source.

### LST amount has no form field

- **Where:** `setup.py:605`, `uganda.py:51`.
- **Detail:** the flat `lst_annual_amount` (100,000) cannot be changed on the form. To use a different LST, add rows to **LST Bands** (Rate = annual amount).

### LST band column label

- **Detail:** the column is labelled **Rate (%)** but holds an annual amount in UGX.

### One-shilling band gaps

- **Where:** `uganda.py:62-76`.
- **Detail:** PAYE is about 0.10–0.60 UGX lower than a gap-free band calculation.

### HRMS income-tax fields disagree with the slip

- **Detail:** the PAYE row is overwritten after HRMS's tax projection. HRMS projection fields on the slip (e.g. **Income Tax Breakup** tab totals) reflect the slab, not the posted PAYE UG.

> **Unverified:** the exact values on the Income Tax Breakup tab of the Uganda slip were not captured.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Kenya](kenya.md), [Tanzania](tanzania.md)
