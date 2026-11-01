---
title: South Sudan
order: 470
---

South Sudan pays in SSP (South Sudanese Pound). South Sudan is registered in the app but **calculates nothing**: `SouthSudanCalculator.compute()` always returns an empty result (`calculators/south_sudan.py:12-14`). The calculator's docstring describes a "Very limited formal payroll framework" and says "No mandatory national social security system exists". It also notes that the tax system "is evolving and varies by sector". The sample data has no South Sudan employees or slips.

> **Unverified:** the statement that South Sudan has no standardised statutory payroll deductions comes from the code comment only. It was not checked against an official source.

## Statutory deductions

None. Enabling South Sudan adds no lines to a salary slip. To deduct anything (sector taxes, or employer pension and insurance schemes), create your own Salary Components and add them to your own Salary Structure.

## Settings

**South Sudan Payroll Settings** is a single DocType. Open it at `/desk/south-sudan-payroll-settings`.

![South Sudan Payroll Settings form](../images/south-sudan-01-settings.png)

| Field label | Fieldname | Type | JSON default | Live value | Used by code? |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | No |
| Enabled (informational) | `enabled` | Check | 1 | 1 | No. The switch is the **South Sudan** check (`enable_south_sudan`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| South Sudan Tax Bands | `pit_bands` | Table (South Sudan PIT Band) | none | empty | No |

`setup_south_sudan()` (`setup.py:4353-4360`) runs from the shared setup list at `setup.py:286`. It only ticks **Enabled** and sets **Effective From** to 2026-01-01, but only when that field is empty. On this site the JSON default of 2025-01-01 was already filled in, so it stayed.

## How deductions are computed

They are not. The engine loads the calculator, receives `{}` and changes nothing on the slip.

## Worked examples

Output of `payroll_africa.api.calculate_deductions` (country `South Sudan`) on this site:

| Gross (SSP) | Deduction lines | Employee total | Employer total | Net pay | Cost to company |
|---|---|---|---|---|---|
| 500,000 | none | 0 | 0 | 500,000 | 500,000 |

The result is the same for any gross: `compute()` does not read the gross.

## Salary structure and components created by setup

None: no Salary Component, no Income Tax Slab and no Salary Structure template.

## Reports

There are no South Sudan-specific reports. The cross-country reports show nothing for South Sudan, because the app posts no South Sudan components.

## Edge cases and known limitations

### Tax Bands table is ignored

- **Where:** `calculators/south_sudan.py:12-14`.
- **Expected:** rows entered in **South Sudan Tax Bands** produce income tax.
- **Actual:** the calculator never reads settings. The table is stored and has no effect.

### Enabled checkbox on this form has no effect

- **Where:** `engine/salary_slip.py:42-57`.
- **Detail:** the engine checks only **Enable Payroll Africa** and the **South Sudan** check in Payroll Africa Settings.

### Not the same country as Sudan

- **Detail:** **Sudan** (SDG) has its own calculator, with NSIF contributions and PIT. See [Sudan](sudan.md). Set each employee's `payroll_country` carefully.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Sudan](sudan.md), [Somalia](somalia.md)
