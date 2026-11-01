---
title: Eritrea
order: 170
---

Eritrea pays in ERN (Eritrean Nakfa). The Eritrea calculator works out National Insurance Corporation of Eritrea (NICE) contributions and a monthly Personal Income Tax (PIT) from the `pit_bands` child table when it is populated; otherwise it falls back to hardcoded monthly brackets. The code says outright that its rates are best-available estimates (`calculators/eritrea.py:1-8`). The sample data has no Eritrea salary slips.

> **Unverified:** none of the Eritrea rates were checked against an official source. Confirm them with the Eritrean authorities before production use.

## Statutory deductions

| Salary Component | Payer | Basis | Rate | Settings field |
|---|---|---|---|---|
| NICE Employee | Employee | Gross pay | 6% | `nice_employee_rate` |
| NICE Employer | Employer only | Gross pay | 6% | `nice_employer_rate` |
| PIT | Employee | Gross − NICE Employee (monthly) | Progressive 0–30% | `pit_bands` when populated; hardcoded monthly brackets as fallback. `tax_free_threshold` sets the monthly floor for the fallback |

NICE Employee has **Exempted From Income Tax** ticked, and the calculator subtracts it before PIT. PIT is returned only when it is greater than 0 (`eritrea.py:25-27`). `nice_ceiling` is never read, so NICE is always uncapped. Eritrea must also be enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

## Settings

**Eritrea Payroll Settings** (`issingle: 1`).

![Eritrea Payroll Settings form](../images/eritrea-01-settings.png)

| Field label | Fieldname | Type | JSON default | Live value | Used by calculator? |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| Enabled (informational) | `enabled` | Check | 1 | 1 | **No**: no code reads it. The switch is the **Eritrea** check (`enable_eritrea`) in Payroll Africa Settings |
| NICE Employee Rate | `nice_employee_rate` | Percent | 6 | 6 | Yes. 0 is valid (no employee NICE). Defaults to 6 when field is absent. |
| NICE Employer Rate | `nice_employer_rate` | Percent | 6 | 6 | Yes. 0 is valid. Defaults to 6 when absent. |
| NICE Ceiling (ERN) | `nice_ceiling` | Currency | 0 | 0 | **No**: never read; NICE is always uncapped. |
| Tax-Free Threshold (ERN) | `tax_free_threshold` | Currency | 800 | 800 | Yes (fallback path only). Ignored when `pit_bands` is populated. |
| Eritrea Tax Bands | `pit_bands` | Table (Eritrea PIT Band) | none | 6 rows (below) | **Yes when populated** (monthly ERN). Empty → hardcoded fallback. |

**PIT Bands child table (monthly ERN amounts):**

| # | From Amount (ERN) | To Amount (ERN) | Rate |
|---|---|---|---|
| 1 | 0 | 800 | 0% |
| 2 | 801 | 1,000 | 5% |
| 3 | 1,001 | 1,500 | 10% |
| 4 | 1,501 | 2,000 | 15% |
| 5 | 2,001 | 3,000 | 20% |
| 6 | 3,001 | 0 (unlimited) | 30% |

## How PIT is computed

`EritreaCalculator.compute()` (`eritrea.py:13-28`) and `_compute_pit()` (`eritrea.py:30-45`):

1. NICE Employee = gross × `nice_employee_rate`; NICE Employer = gross × `nice_employer_rate`.
2. Taxable = max(gross − NICE Employee, 0).
3. **If `pit_bands` is populated**: for each row (monthly ERN), stop when taxable < From Amount. `floor = max(From Amount − 1, 0)`; top = To Amount or taxable when 0. `tax += (min(taxable, top) − floor) × Rate`. PIT = tax.
4. **If `pit_bands` is empty (fallback)**: if taxable ≤ `tax_free_threshold` (default 800), PIT = 0. Apply brackets: 800–1,000 @ 5%; 1,000–1,500 @ 10%; 1,500–2,000 @ 15%; 2,000–3,000 @ 20%; 3,000+ @ 30%.

**PIT** has **Variable Based On Taxable Salary** ticked. When the calculator's PIT is > 0 it overwrites the HRMS value (`engine/salary_slip.py:94-99`). When the calculator's PIT is 0, no PIT key is returned and the HRMS value stays. The slab "Eritrea PAYE 2026" holds the **monthly** bands (0–800, 801–1,000, …), and HRMS reads them as annual. An employee whose taxable pay is at or below 800 a month would keep a non-zero HRMS PIT from the slab — about 178.52 at gross 800 by the HRMS slab formula.

> **Unverified:** there are no Eritrea slips; the figure 178.52 is a hand calculation of the HRMS slab formula, not observed on a real slip.

## Worked examples

Settings in force (live): NICE 6% / 6%, ceiling 0 (ignored). All figures come from `payroll_africa.api.calculate_deductions` (country `Eritrea`) on this site.

| Line (ERN) | Gross 1,500 | Gross 3,000 | Gross 6,000 |
|---|---|---|---|
| NICE Employee | 90.00 | 180.00 | 360.00 |
| Taxable | 1,410 | 2,820 | 5,640 |
| PIT | 51.00 | 299.00 | 1,127.00 |
| Employee total | 141.00 | 479.00 | 1,487.00 |
| Net pay | 1,359.00 | 2,521.00 | 4,513.00 |
| NICE Employer | 90.00 | 180.00 | 360.00 |

Gross 3,000, step by step: taxable 2,820; Band 2 (from 801, floor 800): (1000−800)×5%=10; Band 3 (from 1001, floor 1000): (1500−1000)×10%=50; Band 4 (from 1501, floor 1500): (2000−1500)×15%=75; Band 5 (from 2001, floor 2000): (2820−2000)×20%=164. Total **299**.

## Salary structure and components created by setup

`setup_eritrea()` (`setup.py:3378`) creates the settings, the components below, the slab "Eritrea PAYE 2026" (ERN, the six monthly bands) and the structure **"Eritrea Payroll Template"** (ERN). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PIT | PIT | Deduction | No | Yes |
| NICE Employee | NICEe | Deduction | Yes | No |
| NICE Employer | NICEr | Employer Contribution | No | No |

## Reports

- [Eritrea NICE Remittance](../reports/eritrea-nice-remittance.md)
- [Eritrea PIT Return](../reports/eritrea-pit-return.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### Low earners may keep the HRMS slab PIT

- **Where:** `eritrea.py:25-27`.
- **Detail:** see [How PIT is computed](#how-pit-is-computed). Fix by always returning PIT (as Ethiopia does), or by making the slab bands annual.

### Form fields that do nothing

- **Where:** `eritrea.py`.
- **Detail:** `nice_ceiling` is still never read; NICE is always uncapped. `tax_free_threshold` and `pit_bands` are now read (as of the fix to `eritrea.py`). Changing the threshold or bands on the form has effect when the site has been updated.

### NICE rates support zero values

- **Where:** `eritrea.py:18-19`.
- **Detail:** rates are now read with `is not None`, so setting a rate to 0 is valid. Default 6 applies only when the field is absent from the settings object — not when it is zero.

### Not removed on uninstall

- **Where:** `setup.py:4412-4424`.
- **Detail:** "Eritrea Payroll Template" is not in the `before_uninstall` list.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Ethiopia](ethiopia.md), [Djibouti](djibouti.md), [Sudan](sudan.md)
