---
title: Equatorial Guinea
order: 160
---

Equatorial Guinea is supported by `EquatorialGuineaCalculator` (`calculators/equatorial_guinea.py`) and paid in Central African CFA francs (XAF). The calculator is written to compute:

- CNSS employee and employer contributions, on pay capped at eight times the minimum wage.
- Work Protection Fund (WPF) contributions, on the same capped base.
- Progressive PIT on annualised pay after both employee contributions.

**On this site the calculator fails on every call.** It reads two settings fields, `wpf_employee_rate` and `wpf_employer_rate`, that the DocType does not have (see the limitations section). Setup seeds **Equatorial Guinea Payroll Settings** only. The site has no Equatorial Guinea company or employees.

The registry key is `Equatorial Guinea` (`engine/registry.py:47`), and the enable flag is `enable_equatorial_guinea` (`boot.py:50`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | min(gross, `minimum_wage` × 8) | `cnss_employee_rate` or 4.5% | `cnss_employee_rate`, `minimum_wage` |
| CNSS Employer | Employer | min(gross, `minimum_wage` × 8) | `cnss_employer_rate` or 21.5% | `cnss_employer_rate`, `minimum_wage` |
| WPF Employee | Employee | min(gross, `minimum_wage` × 8) | `wpf_employee_rate` or 0.5% (field missing, so the call crashes) | none exists |
| WPF Employer | Employer | min(gross, `minimum_wage` × 8) | `wpf_employer_rate` or 1% (field missing) | none exists |
| PIT | Employee | (gross − CNSS Employee − WPF Employee) × 12 | Hardcoded annual brackets 10% – 25% above 1,000,000 | None |

With the live minimum wage of 150,000, the contribution ceiling is 1,200,000 a month.

## Settings

**Equatorial Guinea Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/equatorial-guinea-payroll-settings`.

![Equatorial Guinea Payroll Settings form](../images/equatorial-guinea-01-settings.png)

The form's Currency fields show the site default currency symbol (`Sh`), but the values are XAF.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | No code reads it. The switch that takes effect is **Payroll Africa Settings > Enable Equatorial Guinea** (`enable_equatorial_guinea`). |
| **CNSS** section | | | | | |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 4.5 | 4.5 | — |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 21.5 | 21.5 | — |
| CNSS Ceiling (XAF) | `cnss_ceiling` | Currency | 0 | 0 | Not read; the ceiling is `minimum_wage` × 8. |
| Monthly Minimum Wage (XAF) | `minimum_wage` | Currency | 150000 | 150,000 | The ceiling is this value × 8. |
| **PIT** section | | | | | |
| Tax-Free Threshold (XAF) | `pit_threshold` | Currency | 0 | 0 | Not read. |
| **Equatorial Guinea Tax Bands** section | | | | | |
| Equatorial Guinea Tax Bands | `pit_bands` | Table (Equatorial Guinea PIT Band) | — | 5 rows | Not read. |

There are no WPF fields.

**Equatorial Guinea PIT Band** has three columns, all required: **From Amount** (`from_amount`), **To Amount** (`to_amount`) and **Rate (%)** (`rate`). The seeded rows (`setup.py:3031-3037`) match the live table:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 1,400,000 | 0 |
| 1,400,001 | 5,000,000 | 10 |
| 5,000,001 | 10,000,000 | 15 |
| 10,000,001 | 15,000,000 | 20 |
| 15,000,001 | 0 (no limit) | 25 |

**The calculator ignores this table.** Its hardcoded brackets are different: 0% only up to 1,000,000, and 25% from 10,000,000.

## How income tax is computed

`compute()` (`calculators/equatorial_guinea.py:13-35`) works in four steps:

1. Ceiling = (`minimum_wage` or 150,000) × 8, and base = min(gross, ceiling) (lines 16-18).
2. CNSS employee and employer = base × rate (lines 20-23).
3. WPF employee and employer = base × (`wpf_employee_rate` or 0.5)/100 and base × (`wpf_employer_rate` or 1)/100 (lines 25-29). On a real settings document, line 26 raises the error below.
4. Taxable = max(gross − CNSS Employee − WPF Employee, 0).

`_compute_pit(taxable)` (lines 37-47) then works out the tax:

1. Annual = taxable × 12. If annual is 1,000,000 or less, PIT = 0.
2. The hardcoded brackets are: 1,000,000–3,000,000 at 10%, 3,000,000–6,000,000 at 15%, 6,000,000–10,000,000 at 20%, and above 10,000,000 at 25%.
3. Monthly PIT = annual tax / 12.

## Worked examples

On the site, `calculate_deductions(country="Equatorial Guinea", gross_pay=…)` fails with:

```
AttributeError: 'EquatorialGuineaPayrollSettings' object has no attribute 'wpf_employee_rate'. Did you mean: 'cnss_employee_rate'?
```

The figures below come from the same `EquatorialGuineaCalculator` code run outside the site, with the live values passed in a `frappe._dict`. A `frappe._dict` returns `None` for the missing WPF fields, so the 0.5% and 1% fallbacks apply. Settings: employee 4.5%, employer 21.5%, minimum wage 150,000 (ceiling 1,200,000).

> **Unverified:** These are not output of the site, because the site calculator crashes. They show what the code computes once the WPF fields exist or the reads are guarded.

| Gross (XAF) | CNSS Employee | CNSS Employer | WPF Employee | WPF Employer | PIT | Employee total | Net pay | Cost to company |
|---|---|---|---|---|---|---|---|---|
| 200,000 | 9,000 | 43,000 | 1,000 | 2,000 | 10,666.67 | 20,666.67 | 179,333.33 | 245,000 |
| 500,000 | 22,500 | 107,500 | 2,500 | 5,000 | 50,416.67 | 75,416.67 | 424,583.33 | 612,500 |
| 1,200,000 | 54,000 | 258,000 | 6,000 | 12,000 | 197,500 | 257,500 | 942,500 | 1,470,000 |

Worked PIT at 500,000:

- Taxable = 500,000 − 22,500 − 2,500 = 475,000, which is 5,700,000 a year.
- Tax = 2,000,000 × 10% + (5,700,000 − 3,000,000) × 15% = 200,000 + 405,000 = 605,000.
- Monthly PIT = 605,000 / 12 = **50,416.67**.

## Salary structure and components created by setup

`setup_equatorial_guinea()` (`setup.py:3015-3017`) only calls `_create_equatorial_guinea_settings()` (`setup.py:3020-3041`). That function seeds the values above when `pit_bands` is empty. It creates no components, no Income Tax Slab and no salary structure.

On this site, **CNSS Employee**, **CNSS Employer** and **PIT** exist because other countries' setup created them. **WPF Employee** and **WPF Employer** do **not** exist. See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Equatorial Guinea CNSS Remittance](../reports/equatorial-guinea-cnss-remittance.md)
- [Equatorial Guinea PIT Return](../reports/equatorial-guinea-pit-return.md)

## Edge cases and known limitations

1. **Calculator crash (blocking).** `equatorial_guinea.py:26-27` reads `wpf_employee_rate` and `wpf_employer_rate`, and the DocType has neither field.
   - Expected: CNSS, WPF and PIT rows.
   - Actual: `AttributeError` from `calculate_deductions`.
   - [INFERENCE] A slip cannot be calculated while **Enable Equatorial Guinea** is on, because `apply_regional_deductions` runs inside HRMS `calculate_net_pay` without error handling (`engine/salary_slip.py:32`).
   - The unit test passes `wpf_employee_rate=0.5, wpf_employer_rate=1` in a mock settings object (`tests/test_tier4_calculators.py:111`), which hides the bug.
2. **WPF components are missing.** Even after the crash is fixed, the engine would log "Payroll Africa: Missing Salary Component" and drop the two WPF rows (`engine/salary_slip.py:101-106`). The app README lists only "PIT, CNSS (Employee + Employer)" for Equatorial Guinea.
3. **`pit_bands` and `pit_threshold` are ignored.** The seeded table and the hardcoded brackets disagree, so editing the table has no effect.
4. **`cnss_ceiling` is ignored.** The ceiling is always `minimum_wage` × 8.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Countries](README.md)
