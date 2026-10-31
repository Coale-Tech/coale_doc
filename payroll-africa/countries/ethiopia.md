---
title: Ethiopia
order: 190
---

Ethiopia pays in ETB (Ethiopian Birr). The Ethiopia calculator works out pension and Personal Income Tax (PIT) itself. Its PIT figure always replaces whatever HRMS computed from the Income Tax Slab "Ethiopia PIT 2025". Ethiopia is fully implemented. The sample data has no Ethiopia salary slips, so the examples below come from the calculator API.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / Cap | Settings field |
|---|---|---|---|---|
| Pension Employee | Employee | Basic pay (capped at ETB 15,000/mo) | 7% of capped basic | `pension_employee_rate`, `pension_ceiling` |
| Pension Employer | Employer only | Basic pay (capped at ETB 15,000/mo) | 11% of capped basic | `pension_employer_rate`, `pension_ceiling` |
| PIT | Employee | Gross minus employee pension | Progressive 0–35% (6 monthly brackets) | `pit_bands` |

Pension Employee has **Exempted From Income Tax** ticked, and the calculator subtracts it before PIT. Ethiopia must also be enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

## Settings

**Ethiopia Payroll Settings** (`issingle: 1`).

![Ethiopia Payroll Settings form](../images/ethiopia-01-settings.png)

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rates effective date |
| Enabled | `enabled` | Check | 1 | Has no effect: no code reads it. The switch is the **Ethiopia** check (`enable_ethiopia`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| Employee Pension Rate | `pension_employee_rate` | Percent | 7 | Employee pension contribution rate (%) |
| Employer Pension Rate | `pension_employer_rate` | Percent | 11 | Employer pension contribution rate (%) |
| Pension Ceiling | `pension_ceiling` | Currency | 15,000 | Maximum monthly basic salary subject to pension (ETB) |
| PIT Bands | `pit_bands` | Table → Ethiopia PIT Band | See below | Progressive PIT bands (monthly ETB) |

**PIT Bands child table (Ethiopia PIT Band):**

| # | From Amount (ETB) | To Amount (ETB) | Rate |
|---|---|---|---|
| 1 | 0 | 2,000 | 0% |
| 2 | 2,001 | 4,000 | 15% |
| 3 | 4,001 | 7,000 | 20% |
| 4 | 7,001 | 10,000 | 25% |
| 5 | 10,001 | 14,000 | 30% |
| 6 | 14,001 | 0 (unlimited) | 35% |

## How PIT is computed

`EthiopiaCalculator.compute()` (`calculators/ethiopia.py:16-43`):

1. **Basic pay** = the amount of the earnings row whose component is exactly `Basic Salary`. If there is no such row, gross is used (`calculators/base.py:31-36`).
2. **Pension Employee** = min(basic, `pension_ceiling`) × `pension_employee_rate`. **Pension Employer** = min(basic, `pension_ceiling`) × `pension_employer_rate` (`ethiopia.py:45-55`). If a setting is 0 or empty, the code falls back to 15,000 / 7 / 11.
3. **Taxable** = max(gross − Pension Employee, 0).
4. **PIT**: for each row of `pit_bands`, stop when taxable ≤ From Amount. Otherwise tax += (min(taxable, To Amount, or taxable when To Amount is 0) − From Amount) × Rate. When `pit_bands` is empty, `_pit_hardcoded()` (`ethiopia.py:94-113`) uses brackets starting at 2,000 / 4,000 / 7,000 / 10,000 / 14,000, which have no 1-birr gap.

**PIT** has **Variable Based On Taxable Salary** ticked, so HRMS first fills the row from the slab "Ethiopia PIT 2025". That slab has the same **monthly** bands, which HRMS treats as annual. The engine then overwrites the row with the calculator's PIT (`engine/salary_slip.py:94-99`). Ethiopia always returns a PIT key, even when it is 0, so the slab value never survives.

## Worked examples

Settings in force (live): pension 7% / 11%, ceiling 15,000; PIT bands as above. All figures come from `payroll_africa.api.calculate_deductions` (country `Ethiopia`) on this site. The API sets basic = gross when no basic is passed.

| Line (ETB) | Gross 5,000 | Gross 10,000 | Gross 25,000 |
|---|---|---|---|
| Pension Employee | 350.00 | 700.00 | 1,050.00 (ceiling 15,000 × 7%) |
| Taxable | 4,650 | 9,300 | 23,950 |
| PIT | 429.65 | 1,474.40 | 6,331.25 |
| Employee total | 779.65 | 2,174.40 | 7,381.25 |
| Net pay | 4,220.35 | 7,825.60 | 17,618.75 |
| Pension Employer | 550.00 | 1,100.00 | 1,650.00 |

Gross 10,000, step by step: (4,000 − 2,001) × 15% = 299.85; (7,000 − 4,001) × 20% = 599.80; (9,300 − 7,001) × 25% = 574.75. Total 1,474.40.

## Salary structure and components created by setup

`setup_ethiopia()` (`setup.py:1738`) creates the settings, the components below, the slab "Ethiopia PIT 2025" (ETB, the same six bands) and the structure **"Ethiopia Payroll Template"** (ETB). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PIT | PIT | Deduction | No | Yes |
| Pension Employee | PENSe | Deduction | Yes | No |
| Pension Employer | PENSr | Employer Contribution | No | No |

**PIT** is one shared Salary Component. Djibouti, Eritrea, Sudan and other countries' setups use the same name.

## Reports

- [Ethiopia PIT Remittance](../reports/ethiopia-pit-remittance.md)
- [Ethiopia Pension Remittance](../reports/ethiopia-pension-remittance.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### Pension base is basic, not gross

- **Where:** `ethiopia.py:18-29`.
- **Detail:** pension is the only East African contribution worked out on basic pay. The earnings component must be named exactly `Basic Salary`; any other name makes pension fall back to gross.

### One-birr band gaps

- **Where:** `ethiopia.py:76-87`.
- **Detail:** with the configured bands (From 2,001, 4,001, …), up to 5 birr per month escapes tax (0.15–1.65 ETB less PIT). The hardcoded fallback has no gap, so results change if you clear the table.

### Zero-value fallbacks

- **Where:** `ethiopia.py:47-55`.
- **Detail:** `pension_ceiling or 15000` and `rate or 7/11` mean you cannot set a rate or ceiling to 0. A 0 silently becomes the default.

### Setup never refreshes rates

- **Where:** `setup.py:1751`.
- **Detail:** setup exits early once PIT bands exist.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Djibouti](djibouti.md), [Eritrea](eritrea.md), [Sudan](sudan.md)
