---
title: Gabon
order: 200
---

Gabon is supported by `GabonCalculator` (`calculators/gabon.py`) and paid in Central African CFA francs (XAF). The calculator is written to compute CNSS employee and employer contributions on pay capped at 1,500,000 per month, with a switch for the 2026 CNSS reform rates, and progressive IRGP/PIT on annualised pay after the employee's CNSS.

**On this site the calculator fails on every call.** It reads a settings field, `cnss_total_rate`, that the DocType does not have, so no Gabon deductions can be produced until the code is fixed (see limitations). Setup seeds **Gabon Payroll Settings** only. The site has no Gabon company or employees.

The registry key is `Gabon` (`engine/registry.py:36`); the enable flag is `enable_gabon` (`boot.py:39`).

## Statutory deductions

| Component (as emitted) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | min(gross, ceiling) | Reform on: `cnss_employee_rate` or 5%; reform off: or 2.5%. Ceiling 1,500,000 | `use_2026_reform`, `cnss_employee_rate`, `cnss_ceiling` |
| CNSS Employer | Employer | min(gross, ceiling) | Reform on: `cnss_employer_rate` or 18%; reform off: or 16.5% | `cnss_employer_rate`, `cnss_ceiling` |
| PIT (IRGP) | Employee | (gross − CNSS Employee) × 12 | Hardcoded annual brackets 5% – 35% above 2,160,000 | `pit_threshold_annual` only |

The `X or Y` defaults apply only when the settings value is 0 or empty.

## Settings

**Gabon Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/gabon-payroll-settings`.

![Gabon Payroll Settings form](../images/gabon-01-settings.png)

The form's Currency fields show the site default currency symbol (`Sh`). The values are XAF.

| Label | Fieldname | Type | Default | Live | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | Not read by any code. The real switch is **Payroll Africa Settings > Enable Gabon** (`enable_gabon`). |
| **CNSS** section | | | | | |
| Use 2026 Reform Rates | `use_2026_reform` | Check | 1 | 1 | Selects which fallback rates apply when the rate fields are empty. |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 2.5 | 5 | — |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 20.1 | 18 | — |
| CNSS Ceiling (XAF) | `cnss_ceiling` | Currency | 1500000 | 1,500,000 | — |
| **PIT** section | | | | | |
| PIT Annual Threshold (XAF) | `pit_threshold_annual` | Currency | 2160000 | 2,160,000 | — |
| **Gabon Tax Bands** section | | | | | |
| Gabon Tax Bands | `pit_bands` | Table (Gabon PIT Band) | — | 7 rows | — |

**Gabon PIT Band** columns: **From Amount** (`from_amount`), **To Amount** (`to_amount`), **Rate (%)** (`rate`), all required. Seeded rows (`setup.py:3000-3008`), same as live:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 1,500,000 | 0 |
| 1,500,001 | 1,920,000 | 5 |
| 1,920,001 | 2,700,000 | 10 |
| 2,700,001 | 3,600,000 | 15 |
| 3,600,001 | 5,160,000 | 20 |
| 5,160,001 | 7,500,000 | 25 |
| 7,500,001 | 0 (no limit) | 35 |

**The calculator never reads this table.** PIT uses the hardcoded brackets below, which differ from the seeded rows.

## How income tax is computed

`compute()` (`calculators/gabon.py:31-75`):

1. Line 36 reads `use_2026_reform`. Lines 40-47 then pick the rates. Line 40 reads `self.settings.cnss_total_rate`, which is not a field of **Gabon Payroll Settings**, and raises the error below. The value would not be used anyway.
2. CNSS base = min(gross, `cnss_ceiling` or 1,500,000). Employee and employer contributions = base × rate.
3. Taxable = max(gross − CNSS Employee, 0).

`_compute_pit(taxable)` (`gabon.py:77-118`):

1. Annual = taxable × 12. If annual ≤ `pit_threshold_annual` (2,160,000), PIT = 0.
2. Hardcoded annual brackets: 2,160,000–3,000,000 at 5%; 3,000,000–4,800,000 at 10%; 4,800,000–7,200,000 at 15%; 7,200,000–9,600,000 at 20%; 9,600,000–12,000,000 at 25%; 12,000,000–24,000,000 at 30%; above 24,000,000 at 35%.
3. Monthly PIT = annual tax / 12; the PIT row is emitted only if > 0.

The first bracket's lower bound is hardcoded at 2,160,000 (`gabon.py:101`). If you raise `pit_threshold_annual`, PIT on income just above the new threshold still includes tax from 2,160,000 upwards.

## Worked examples

On the site, `calculate_deductions(country="Gabon", gross_pay=…)` fails for every amount with:

```
AttributeError: 'GabonPayrollSettings' object has no attribute 'cnss_total_rate'
```

The figures below come from running the same `GabonCalculator` code outside the site, with the live values passed as a `frappe._dict`. A `frappe._dict` returns `None` for the missing `cnss_total_rate`, which simulates the fixed code. Settings: reform on, employee 5%, employer 18%, ceiling 1,500,000, threshold 2,160,000.

> **Unverified:** These are not output of the site, because the site calculator crashes. They show what the code computes once the `cnss_total_rate` read is removed.

| Gross (XAF) | CNSS Employee | CNSS Employer | PIT | Employee total | Net pay | Cost to company |
|---|---|---|---|---|---|---|
| 200,000 | 10,000 | 36,000 | 500 | 10,500 | 189,500 | 236,000 |
| 500,000 | 25,000 | 90,000 | 29,750 | 54,750 | 445,250 | 590,000 |
| 1,500,000 | 75,000 | 270,000 | 266,000 | 341,000 | 1,159,000 | 1,770,000 |

PIT at 500,000 is computed as follows. The taxable amount is 475,000, which is 5,700,000 a year. Tax = (3,000,000 − 2,160,000) × 5% + 1,800,000 × 10% + 900,000 × 15% = 42,000 + 180,000 + 135,000 = 357,000. That gives 357,000 / 12 = **29,750** a month.

## Salary structure and components created by setup

`setup_gabon()` (`setup.py:2985-2987`) only calls `_create_gabon_settings()` (`setup.py:2990-3012`). That seeds the settings above when `pit_bands` is empty, including `effective_from` 2026-01-01 and rates 5 / 18. It creates no components, Income Tax Slab or salary structure.

The components the calculator writes to exist on this site because other countries' setup created them:

- **CNSS Employee**: Deduction, abbr CNSSe, exempt from income tax.
- **CNSS Employer**: Employer Contribution, abbr CNSSr.
- **PIT**: Deduction, `variable_based_on_taxable_salary` 1.

Create a Gabon salary structure manually; see [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Gabon CNSS Remittance](../reports/gabon-cnss-remittance.md)
- [Gabon IRGP Return](../reports/gabon-irgp-return.md)

## Edge cases and known limitations

1. **Calculator crash (blocking).** `gabon.py:40` and `gabon.py:45` read `self.settings.cnss_total_rate`. The DocType has no such field, so attribute access on the settings document raises `AttributeError`.
   - Expected: CNSS and PIT rows.
   - Actual: `calculate_deductions` fails. `apply_regional_deductions` has no error handling (`engine/salary_slip.py:32`) and runs inside HRMS `calculate_net_pay` (`hrms/payroll/doctype/salary_slip/salary_slip.py:866`), so [INFERENCE] a Gabon slip cannot be calculated or saved while **Enable Gabon** is on.
   - The unit test passes `cnss_total_rate=23` through a mock settings object (`tests/test_tier3_calculators.py:44-47`), which hides the bug.
2. **`pit_bands` ignored.** The seeded table (0% to 1,500,000, then 5% …) differs from the hardcoded brackets (0% to 2,160,000, then 5% …). Editing the table has no effect.
3. **DocType defaults disagree with code and setup.** The JSON defaults are employee 2.5% and employer 20.1%. Setup seeds 5 / 18, and the code falls back to 5 / 18 with the reform on, or 2.5 / 16.5 with it off. A fresh settings record created from JSON defaults, without setup, would charge 2.5% / 20.1%.
4. **Module docstring describes other rates** (`gabon.py:1-22`): pension 5% / 11%, family 5%, work injury 2%, CNAMGS 4.1%. Only CNSS employee and employer are implemented.
5. **The first bracket starts at a hardcoded 2,160,000**, whatever `pit_threshold_annual` is set to (see How income tax is computed).

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Congo](congo.md)
- [Countries](README.md)
