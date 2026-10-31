---
title: Ghana
order: 220
---

Ghana is supported by the `GhanaCalculator` using the Ghana Cedi (GHS). The calculator computes SSNIT (Social Security and National Insurance Trust) employee and employer pension contributions, Tier 2 occupational pension, and PAYE income tax directly using a 7-band progressive scale. PAYE is computed inside the calculator (not delegated to an HRMS Income Tax Slab), so it appears on salary slips regardless of slab configuration. The site has no Ghana employees; worked examples use `calculate_deductions`.

## Statutory deductions

| Component | Who pays | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| SSNIT Employee | Employee | Basic salary | 5.5% (configurable) | `ssnit_employee_rate` |
| SSNIT Employer | Employer | Basic salary | 13% (configurable) | `ssnit_employer_rate` |
| Tier 2 Pension Employer | Employer | Basic salary | 5% (configurable) | `tier2_employer_rate` |
| PAYE | Employee | Chargeable income (gross − SSNIT employee) | Progressive 0–35% — see bands below | `paye_bands` in settings |

**SSNIT ceiling:** `ssnit_ceiling` defaults to 0 (no cap). Set to a positive GHS amount to cap the basic salary subject to SSNIT.

**PAYE basis:** Chargeable income = gross pay − SSNIT employee deduction. PAYE is calculated on a monthly basis converted from annual bands.

## Settings

**Ghana Payroll Settings** (`ghana-payroll-settings`) is a single-instance DocType. Open at `/app/ghana-payroll-settings`.

![Ghana Payroll Settings form](../images/ghana-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Reference date for rate applicability. |
| Enabled | `enabled` | Check | 1 | Enables Ghana deductions. |
| **SSNIT** section | | | | |
| SSNIT Employee Rate | `ssnit_employee_rate` | Percent | 5.5 | Employee SSNIT contribution on basic salary. |
| SSNIT Employer Rate | `ssnit_employer_rate` | Percent | 13 | Employer SSNIT Tier 1 contribution on basic salary. |
| SSNIT Ceiling | `ssnit_ceiling` | Currency | 0 | Maximum basic salary subject to SSNIT. 0 = no cap. |
| **Tier 2 Pension** section | | | | |
| Tier 2 Employer Rate | `tier2_employer_rate` | Percent | 5 | Employer Tier 2 contribution on basic salary, remitted to NPRA-licensed trustee. |
| **PAYE** section | | | | |
| PAYE Bands | `paye_bands` | Table | — | Child table (`Ghana PAYE Band`) with annual progressive PAYE bands in GHS. |

### Seeded PAYE band rows

These annual GHS bands are seeded by `setup_ghana()` into both the settings table and the HRMS Income Tax Slab "Ghana PAYE 2025". The GhanaCalculator applies them internally (after multiplying monthly income by 12), so HRMS slab computation is redundant for Ghana.

| From (GHS/year) | To (GHS/year) | Rate |
|---|---|---|
| 0 | 5,880 | 0% |
| 5,881 | 7,200 | 5% |
| 7,201 | 8,760 | 10% |
| 8,761 | 46,760 | 17.5% |
| 46,761 | 238,760 | 25% |
| 238,761 | 604,760 | 30% |
| 604,761 | unlimited | 35% |

## How PAYE is computed

The GhanaCalculator computes PAYE in `_compute_paye()`:

1. Monthly chargeable income = gross pay − SSNIT employee (5.5% of basic).
2. Annual chargeable = monthly × 12.
3. Annual PAYE is computed by applying the 7-band progressive scale to the annual figure.
4. Monthly PAYE = annual tax ÷ 12.

When `paye_bands` are populated in **Ghana Payroll Settings**, the bands from the settings table are used; otherwise the hard-coded 2025 GRA bands apply.

## Worked examples

Settings in force: `ssnit_employee_rate=5.5`, `ssnit_employer_rate=13`, `ssnit_ceiling=0`, `tier2_employer_rate=5`. Basic pay = 60% of gross.

### Example 1 — GHS 2,000 gross (basic = GHS 1,200)

| Component | Amount (GHS) | Party |
|---|---|---|
| SSNIT Employee | 66.00 (5.5% × 1,200) | Employee |
| PAYE | 229.17 | Employee |
| SSNIT Employer | 156.00 (13% × 1,200) | Employer |
| Tier 2 Pension Employer | 60.00 (5% × 1,200) | Employer |
| **Employee total** | **295.17** | |
| **Net pay** | **1,704.83** | |

**PAYE walk-through:** Chargeable = 2,000 − 66 = 1,934/month → annual 23,208.  
Annual PAYE: (7,200−5,881)×5% + (8,760−7,200)×10% + (23,208−8,760)×17.5% = 65.95 + 156 + 2,528.40 = 2,750.35/year → 229.20/month ≈ 229.17.

### Example 2 — GHS 5,000 gross (basic = GHS 3,000)

| Component | Amount (GHS) | Party |
|---|---|---|
| SSNIT Employee | 165.00 | Employee |
| PAYE | 807.20 | Employee |
| SSNIT Employer | 390.00 | Employer |
| Tier 2 Pension Employer | 150.00 | Employer |
| **Employee total** | **972.20** | |
| **Net pay** | **4,027.80** | |

### Example 3 — GHS 15,000 gross (basic = GHS 9,000)

| Component | Amount (GHS) | Party |
|---|---|---|
| SSNIT Employee | 495.00 | Employee |
| PAYE | 3,224.70 | Employee |
| SSNIT Employer | 1,170.00 | Employer |
| Tier 2 Pension Employer | 450.00 | Employer |
| **Employee total** | **3,719.70** | |
| **Net pay** | **11,280.30** | |

## Salary structure and components created by setup

`setup_ghana()` (`setup.py:2072`) creates:

| Component | Abbreviation | Type | `exempted_from_income_tax` | `variable_based_on_taxable_salary` |
|---|---|---|---|---|
| PAYE | PAYE | Deduction | No | **Yes** (HRMS slab — redundant for Ghana) |
| SSNIT Employee | SSNITe | Deduction | **Yes** | No |
| SSNIT Employer | SSNITr | Employer Contribution | No | No |
| Tier 2 Pension Employer | T2PENSr | Employer Contribution | No | No |

**Salary structure:** "Ghana Payroll Template" (currency GHS).  
**Income Tax Slab:** "Ghana PAYE 2025" (currency GHS) with the same annual bands. Because the GhanaCalculator computes PAYE itself, this slab is informational/redundant — HRMS may also compute PAYE from the slab if the `PAYE` component's `variable_based_on_taxable_salary` flag triggers it, potentially double-counting.

## Reports

| Report | Slug |
|---|---|
| Ghana PAYE Schedule | [ghana-paye-schedule](../reports/ghana-paye-schedule.md) |
| Ghana SSNIT Remittance | [ghana-ssnit-remittance](../reports/ghana-ssnit-remittance.md) |

## Edge cases and known limitations

1. **Potential PAYE double-count**: The `PAYE` salary component is created with `variable_based_on_taxable_salary = 1`. HRMS computes this from the "Ghana PAYE 2025" Income Tax Slab and writes the amount to the component. `apply_regional_deductions` then also calls `GhanaCalculator.compute()`, which returns a separate PAYE figure. Depending on processing order, the final slip may show the calculator's value, the HRMS slab value, or a sum of both.

2. **SSNIT basis is basic pay, not gross**: SSNIT is calculated on `basic_pay` passed to the calculator (defaults to gross if not supplied). Ensure the salary structure passes the correct basic component.

3. **No SSNIT cap**: With `ssnit_ceiling = 0`, there is no cap. The GRA/SSNIT do not publish a statutory ceiling, but high-earning employers may negotiate a pensionable salary ceiling with SSNIT.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
- [Ghana PAYE Schedule report](../reports/ghana-paye-schedule.md)
- [Ghana SSNIT Remittance report](../reports/ghana-ssnit-remittance.md)
