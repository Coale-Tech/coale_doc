---
title: Somalia
order: 450
---

Somalia pays in SOS (Somali Shilling). Somalia is registered in the app but **calculates nothing**: `SomaliaCalculator.compute()` always returns an empty result (`calculators/somalia.py:13-15`). The calculator's docstring gives the reason: "Somalia has no mandatory national social security system. Some private schemes exist but are not statutory." It continues: "Users should configure custom deductions if private schemes apply." The sample data has no Somalia employees or slips.

> **Unverified:** the statement that Somalia has no statutory payroll deductions comes from the code comment only. It was not checked against an official source.

## Statutory deductions

None. Enabling Somalia adds no lines to a salary slip. To deduct anything (a private pension, insurance, or income tax), create your own Salary Components and add them to your own Salary Structure.

## Settings

**Somalia Payroll Settings** is a single DocType. Open it at `/desk/somalia-payroll-settings`.

![Somalia Payroll Settings form](../images/somalia-01-settings.png)

| Field label | Fieldname | Type | JSON default | Live value | Used by code? |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | No |
| Enabled (informational) | `enabled` | Check | 1 | 1 | No. The switch is the **Somalia** check (`enable_somalia`) in [Payroll Africa Settings](../reference/payroll-africa-settings.md) |
| Somalia Tax Bands | `pit_bands` | Table (Somalia PIT Band) | none | empty | No |

`setup_somalia()` (`setup.py:4343-4350`) runs from the shared setup list at `setup.py:286`. It only ticks **Enabled** and sets **Effective From** to 2026-01-01, but only when that field is empty. On this site the JSON default of 2025-01-01 was already filled in, so it stayed.

## How deductions are computed

They are not. The engine loads the calculator, receives `{}` and changes nothing on the slip. Gross pay equals net pay unless you add your own components.

## Worked examples

Output of `payroll_africa.api.calculate_deductions` (country `Somalia`) on this site:

| Gross (SOS) | Deduction lines | Employee total | Employer total | Net pay | Cost to company |
|---|---|---|---|---|---|
| 500,000 | none | 0 | 0 | 500,000 | 500,000 |

The result is the same for any gross: `compute()` does not read the gross.

## Salary structure and components created by setup

None: no Salary Component, no Income Tax Slab and no Salary Structure template. See [Salary components and structures](../reference/salary-components-and-structures.md) for the countries that do get them.

## Reports

There are no Somalia-specific reports. The cross-country reports show nothing for Somalia, because the app posts no Somalia components.

## Edge cases and known limitations

### Tax Bands table is ignored

- **Where:** `calculators/somalia.py:13-15`.
- **Expected:** rows entered in **Somalia Tax Bands** produce income tax.
- **Actual:** the calculator never reads settings. The table is stored and has no effect.

### Enabled checkbox on this form has no effect

- **Where:** `engine/salary_slip.py:42-57`.
- **Detail:** the engine checks only **Enable Payroll Africa** and the **Somalia** check in Payroll Africa Settings.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [South Sudan](south-sudan.md), [Djibouti](djibouti.md)
