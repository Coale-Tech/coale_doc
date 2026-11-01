---
title: Sudan
order: 480
---

Sudan pays in SDG (Sudanese Pound). The Sudan calculator works out National Social Insurance Fund (NSIF) contributions, capped at a monthly ceiling, and a Personal Income Tax (PIT). PIT is computed on annualised income from brackets **hardcoded** in the calculator. Both the code and setup describe the rates as estimates: "Data reliability is low due to conflict situation" (`calculators/sudan.py:1-9`) and "estimates — CONFIRM-NEEDED, conflict-affected" (`setup.py:3199`). The sample data has no Sudan salary slips.

> **Unverified:** none of the Sudan rates were checked against an official source. Confirm them with the Sudanese authorities before production use.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / Ceiling | Settings field |
|---|---|---|---|---|
| NSIF Employee | Employee | Gross pay (capped at `nsif_ceiling`) | 8% of capped gross | `nsif_employee_rate`, `nsif_ceiling` |
| NSIF Employer | Employer only | Gross pay (capped at `nsif_ceiling`) | 17% of capped gross | `nsif_employer_rate`, `nsif_ceiling` |
| PIT | Employee | Gross − NSIF Employee, annualised | Progressive 0–20% on annual income, ÷ 12 | None: brackets hardcoded in `sudan.py:36-37` (`pit_bands` is ignored) |

NSIF Employee has **Exempted From Income Tax** ticked, and the calculator subtracts it before PIT. PIT is returned only when it is greater than 0 (`sudan.py:26-28`). Sudan must also be enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

## Settings

**Sudan Payroll Settings** (`issingle: 1`).

![Sudan Payroll Settings form](../images/sudan-01-settings.png)

| Field label | Fieldname | Type | JSON default | Live value | Used by calculator? |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | No |
| Enabled (informational) | `enabled` | Check | 1 | 1 | **No**: no code reads it. The switch is the **Sudan** check (`enable_sudan`) in Payroll Africa Settings |
| NSIF Employee Rate | `nsif_employee_rate` | Percent | 8 | 8 | Yes. 0 is valid (no employee NSIF). Defaults to 8 when absent. |
| NSIF Employer Rate | `nsif_employer_rate` | Percent | 17 | 17 | Yes. 0 is valid. Defaults to 17 when absent. |
| NSIF Ceiling (SDG) | `nsif_ceiling` | Currency | 100,000 | 100,000 | Yes. 0 means uncapped. Defaults to 100,000 when absent. |
| Tax-Free Threshold (SDG) | `tax_free_threshold` | Currency | 0 | 0 | Yes (fallback path only). JSON default is 0; see edge cases. Ignored when `pit_bands` is populated. |
| Sudan Tax Bands | `pit_bands` | Table (Sudan PIT Band) | none | 4 rows (below) | **Yes when populated** (annual SDG). Empty → hardcoded fallback. |

**PIT Bands child table (annual SDG amounts — divided by 12 for monthly PIT):**

| # | From Amount (SDG annual) | To Amount (SDG annual) | Rate |
|---|---|---|---|
| 1 | 0 | 120,000 | 0% |
| 2 | 120,001 | 360,000 | 10% |
| 3 | 360,001 | 720,000 | 15% |
| 4 | 720,001 | 0 (unlimited) | 20% |

## How PIT is computed

`SudanCalculator.compute()` (`sudan.py:13-29`) and `_compute_pit()` (`sudan.py:31-41`):

1. NSIF base = min(gross, `nsif_ceiling`) when ceiling > 0, else gross. NSIF Employee = base × `nsif_employee_rate`; NSIF Employer = base × `nsif_employer_rate`.
2. Monthly taxable = max(gross − NSIF Employee, 0). Annual = monthly × 12.
3. **If `pit_bands` is populated**: for each row (annual SDG), stop when annual < From Amount. `floor = max(From Amount − 1, 0)`; top = To Amount or annual when 0. `tax += (min(annual, top) − floor) × Rate`. PIT = tax ÷ 12.
4. **If `pit_bands` is empty (fallback)**: if annual ≤ `tax_free_threshold` (JSON default 0; effective floor is 120,000 because the first bracket starts there), PIT = 0. Apply brackets: 120,000–360,000 @ 10%; 360,000–720,000 @ 15%; 720,000+ @ 20%. PIT = annual tax ÷ 12.

**PIT** has **Variable Based On Taxable Salary** ticked. When the calculator's PIT is > 0 it overwrites the HRMS value (`engine/salary_slip.py:94-99`). When it is 0, the HRMS value from the slab "Sudan PIT 2025" stays.

> **Unverified:** no Sudan slips exist, so the slip-level behaviour was not observed.

## Worked examples

Settings in force (live): NSIF 8% / 17%, ceiling 100,000. All figures come from `payroll_africa.api.calculate_deductions` (country `Sudan`) on this site.

| Line (SDG) | Gross 100,000 | Gross 300,000 | Gross 600,000 |
|---|---|---|---|
| NSIF Employee | 8,000.00 | 8,000.00 (capped) | 8,000.00 (capped) |
| Annual taxable | 1,104,000 | 3,504,000 | 7,104,000 |
| PIT | 12,900.00 | 52,900.00 | 112,900.00 |
| Employee total | 20,900.00 | 60,900.00 | 120,900.00 |
| Net pay | 79,100.00 | 239,100.00 | 479,100.00 |
| NSIF Employer | 17,000.00 | 17,000.00 | 17,000.00 |

Gross 100,000, step by step: (360,000 − 120,000) × 10% = 24,000; (720,000 − 360,000) × 15% = 54,000; (1,104,000 − 720,000) × 20% = 76,800. Annual 154,800 ÷ 12 = 12,900.

## Salary structure and components created by setup

`setup_sudan()` (`setup.py:3188`) creates the settings, the components below, the slab "Sudan PIT 2025" (SDG, the four annual bands) and the structure **"Sudan Payroll Template"** (SDG). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PIT | PIT | Deduction | No | Yes |
| NSIF Employee | NSIFe | Deduction | Yes | No |
| NSIF Employer | NSIFr | Employer Contribution | No | No |

## Reports

- [Sudan NSIF Remittance](../reports/sudan-nsif-remittance.md)
- [Sudan PIT Return](../reports/sudan-pit-return.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### pit_bands table now affects PIT

- **Where:** `sudan.py:44-67`.
- **Detail:** when **Sudan Tax Bands** is populated (it is on this site — 4 rows from `setup_sudan()`), the calculator uses those rows with `floor = max(From Amount − 1, 0)`. The hardcoded fallback only applies when the table is empty. Both paths give the same result for the bands the setup creates.

### NSIF rates and ceiling zero-value semantics

- **Where:** `sudan.py:19-28`.
- **Detail:** all three NSIF fields use `is not None`. Setting `nsif_ceiling` to 0 means uncapped. Setting a rate to 0 means no NSIF. Defaults (8% / 17% / 100,000) apply only when the field is absent from the settings object — not when it is zero.

### tax_free_threshold JSON default is 0

- **Where:** `sudan_payroll_settings.json`.
- **Detail:** the JSON default is 0. With threshold 0 the early-exit check passes all income to the bracket loop. However, the first bracket starts at 120,000, so income below 120,000/year still has zero tax. The effective tax-free amount (120,000/year) is a property of the bracket structure, not the threshold field.

### Not removed on uninstall

- **Where:** `setup.py:4412-4424`.
- **Detail:** "Sudan Payroll Template" is not in the `before_uninstall` list.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [South Sudan](south-sudan.md), [Ethiopia](ethiopia.md), [Eritrea](eritrea.md)
