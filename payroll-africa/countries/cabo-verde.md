---
title: Cabo Verde
order: 150
---

Cabo Verde uses the Cape Verdean escudo (CVE). `CaboVerdeCalculator` (`calculators/cabo_verde.py`) is meant to compute:

- INPS social security for employee and employer, capped at `inps_ceiling` (CVE 80,000 on this site)
- employer work injury insurance by risk class
- the IRPC income tax, stored on the `PIT` component, using three hardcoded brackets above a CVE 220,000 annual threshold

**On this site the calculator fails.** It reads a settings attribute that does not exist, so `calculate_deductions("Cabo Verde", ...)` raises `AttributeError`. See the edge cases below. No employees on this site have `payroll_country` = Cabo Verde. The worked examples below come from running the real calculator class with the missing attribute patched in memory.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap (live) | Settings field |
|---|---|---|---|---|
| INPS Employee | Employee | `min(gross, inps_ceiling)` | 8.5% | `inps_employee_rate` (fallback 8.5) |
| INPS Employer | Employer | same base | 16% | `inps_employer_rate` (fallback 16) |
| Work Injury Insurance | Employer | **uncapped** gross | risk 1 = 2%, 2 = 4%, 3 = 6% | code reads `work_injury_risk`, which does not exist; the field is `work_injury_rate` (live 2) |
| PIT (IRPC) | Employee | `gross − INPS Employee`, × 12 | 0% up to CVE 220,000/yr, then 16.5/23.1/27.5% | none: hardcoded in `_compute_pit` (`cabo_verde.py:39-49`) |

The ceiling is `inps_ceiling or 80000` (`cabo_verde.py:19`).

## Settings

**Cabo Verde Payroll Settings** is a Single DocType at `/app/cabo-verde-payroll-settings`. The engine applies Cabo Verde deductions only when **Enable Payroll Africa** (`enabled`) and **Cabo Verde** (`enable_cabo_verde`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md) (`engine/salary_slip.py:42-57`). The **Enabled** checkbox on this form is not read.

![Cabo Verde Payroll Settings form with INPS, IRPC and tax band sections](../images/cabo-verde-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Live value | Read by calculator |
|---|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | 1 | No |
| INPS | INPS Employee Rate | `inps_employee_rate` | Percent | 8 | 8.5 | Yes |
| INPS | INPS Employer Rate | `inps_employer_rate` | Percent | 16 | 16 | Yes |
| INPS | INPS Ceiling (CVE) | `inps_ceiling` | Currency | 0 | 80,000 | Yes |
| INPS | Work Injury Rate | `work_injury_rate` | Percent | 1 | 2 | **No** (the code asks for `work_injury_risk`) |
| IRPC | Tax-Free Threshold (CVE) | `tax_free_threshold` | Currency | 0 | 220,000 | No |
| Cabo Verde Tax Bands | Cabo Verde Tax Bands | `pit_bands` | Table (Cabo Verde IRPC Band) | — | 4 rows | No |

No field has a description. The band table's Currency columns have no currency option, so the grid shows the site default currency symbol (`Sh` on this site) instead of CVE.

**Cabo Verde IRPC Band** columns: From Amount (`from_amount`, Currency), To Amount (`to_amount`, Currency, 0 = no limit), Rate (%) (`rate`, Percent). Rows seeded by `setup.py` (live):

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 220,000 | 0 |
| 220,001 | 960,000 | 16.5 |
| 960,001 | 1,800,000 | 23.1 |
| 1,800,001 | 0 | 27.5 |

The table matches the code but is not read. Editing it, or `tax_free_threshold`, has no effect.

## How income tax is computed

1. Taxable pay is `max(gross − INPS Employee, 0)` (`cabo_verde.py:33`).
2. Annual taxable pay is the monthly figure × 12. At CVE 220,000 or less, tax is 0 (`cabo_verde.py:42`).
3. Tax is charged on each slice: 16.5% from 220,000 to 960,000, 23.1% to 1,800,000, and 27.5% above that.
4. The monthly IRPC is the annual tax ÷ 12. The `PIT` row is returned only when it is above 0.

## Worked examples

The real `calculate_deductions("Cabo Verde", 30000)` fails with:

```
AttributeError: 'CaboVerdePayrollSettings' object has no attribute 'work_injury_risk'
```

The figures below come from `CaboVerdeCalculator(settings).compute(...)`, run against the live settings document after setting `settings.work_injury_risk` in memory. Nothing was saved. INPS and IRPC do not depend on the risk class. Work injury is shown for class 1 (the code fallback, 2%) and class 2 (the live `work_injury_rate` value, 4%).

| Gross (CVE) | INPS Emp. | INPS Empr. | Work injury (class 1 / 2) | PIT | Net pay | Cost to company (class 1 / 2) |
|---:|---:|---:|---:|---:|---:|---:|
| 30,000 | 2,550 | 4,800 | 600 / 1,200 | 1,504.25 | 25,945.75 | 35,400 / 36,000 |
| 80,000 | 6,800 | 12,800 | 1,600 / 3,200 | 9,053 | 64,147 | 94,400 / 96,000 |
| 200,000 | 6,800 | 12,800 | 4,000 / 8,000 | 38,225 | 154,975 | 216,800 / 220,800 |

- **30,000:** taxable 27,450, which is 329,400/yr. 109,400 × 16.5% = 18,051, and 18,051 ÷ 12 = 1,504.25.
- **80,000:** taxable 73,200, which is 878,400/yr. 658,400 × 16.5% = 108,636, and 108,636 ÷ 12 = 9,053.
- **200,000:** the INPS base is capped at 80,000. Taxable 193,200 is 2,318,400/yr. 122,100 + 194,040 + 518,400 × 27.5% = 458,700, and 458,700 ÷ 12 = 38,225.

## Salary structure and components created by setup

`setup_cabo_verde()` (`setup.py:3641`) runs four steps:

1. `_create_cabo_verde_settings()` seeds the values above, including `work_injury_rate = 2` (`setup.py:3659`). It skips if bands already exist.
2. `_create_cabo_verde_salary_components()` creates the components. The live state is:

   | Component | Abbr (live) | Type | Exempt from income tax | Statistical / not in total (live) |
   |---|---|---|---|---|
   | PIT | PIT | Deduction | No (variable based on taxable salary) | No |
   | INPS Employee | INPSe | Deduction | Yes | No |
   | INPS Employer | INPSr | Employer Contribution | No | No |
   | Work Injury Insurance | WII | Employer Contribution | No | Yes / Yes |

   `Work Injury Insurance` is shared with Guinea. Cabo Verde's setup sets it as statistical and not in total (`setup.py:3678`), and that setting also applies to Guinea.
3. `_create_cabo_verde_income_tax_slab()` creates **Cabo Verde IRPC 2026** (CVE, effective 2025-01-01). It is a **draft** and is not used by the calculator.
4. `_create_salary_structure()` creates the **Cabo Verde Payroll Template** (CVE, Monthly, active, **draft**) for the default company. Earnings: Basic Salary (`base`). Deductions: PIT, INPS Employee. Employer contributions: INPS Employer, Work Injury Insurance.

At slip time, `apply_regional_deductions` overwrites the matching deduction rows. Employer components are appended to `deductions` as statistical rows that are not included in the total (`engine/salary_slip.py:83-121`). See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [Cabo Verde INPS Remittance](../reports/cabo-verde-inps-remittance.md)
- [Cabo Verde IRPC Return](../reports/cabo-verde-irpc-return.md)

## Edge cases and known limitations

1. **The calculator crashes.**
   - Cause: `cabo_verde.py:28` reads `self.settings.work_injury_risk`, but the DocType field is `work_injury_rate`.
   - Expected: deductions are computed. Actual: `AttributeError` from `calculate_deductions`.
   - Why the tests pass: the unit test passes `MockSettings(..., work_injury_risk=1)` (`tests/test_tier4_calculators.py:498`), so it never hits the real field.
   - Real slips: `apply_regional_deductions` calls the same `compute()`, so a Cabo Verde Salary Slip would raise the same error while it is being calculated.
   > **Unverified:** the slip-level failure. There are no Cabo Verde employees, so no slip was created.
2. **The work injury field's meaning does not match.** The field is labelled "Work Injury Rate" with type Percent, but the code expects a risk class (1, 2 or 3, mapped to 2 / 4 / 6%). If only the fieldname were fixed, the live value 2 would mean class 2 (4%), not 2%.
3. **Work injury uses uncapped gross.** `cabo_verde.py:30` uses `gross`, while INPS uses the capped base.
4. **Defaults and naming do not match.**
   - The DocType default for `inps_employee_rate` is 8, while the code and setup use 8.5.
   - The DocType default for `inps_ceiling` is 0, but the code treats 0 as 80,000, so INPS cannot be uncapped.
   - The module docstring (`cabo_verde.py:7-8`) says "PIT (IRPS)" with a threshold of "~CVE 300,000". The code uses 220,000, and the settings, band and slab names use IRPC.
5. **The band table and threshold are ignored.** `pit_bands` and `tax_free_threshold` are never read.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
