---
title: Djibouti
order: 130
---

Djibouti pays in DJF (Djiboutian Franc). The Djibouti calculator works out CNSS (Caisse Nationale de Sécurité Sociale) contributions, capped at a monthly ceiling, and Personal Income Tax (PIT). PIT is computed on annualised income from brackets **hardcoded** in the calculator. Djibouti is implemented, with lower confidence than the larger markets. The sample data has no Djibouti salary slips.

> **Unverified:** the source code cites "PwC WWTS 2024; ISSA health branch 2%/5%" (`setup.py:3336`) and the calculator docstring says "limited data" (`calculators/djibouti.py:1-7`). The rates were not checked against CNSS Djibouti or the tax authority. Confirm them before production use.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / Ceiling | Settings field |
|---|---|---|---|---|
| CNSS Employee | Employee | Gross pay (capped at `cnss_ceiling`) | 2% of capped gross | `cnss_employee_rate`, `cnss_ceiling` |
| CNSS Employer | Employer only | Gross pay (capped at `cnss_ceiling`) | 5% of capped gross | `cnss_employer_rate`, `cnss_ceiling` |
| PIT | Employee | Gross − CNSS Employee, annualised | Progressive 0–30% on annual income, ÷ 12 | None: brackets hardcoded in `djibouti.py:32-35` (`pit_bands` is ignored) |

CNSS Employee has **Exempted From Income Tax** ticked, and the calculator subtracts it before PIT. The calculator returns PIT only when it is greater than 0 (`djibouti.py:24-26`). Djibouti must also be enabled in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

## Settings

**Djibouti Payroll Settings** (`issingle: 1`).

![Djibouti Payroll Settings form](../images/djibouti-01-settings.png)

| Field label | Fieldname | Type | JSON default | Live value | Used by calculator? |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2026-01-01 | No |
| Enabled | `enabled` | Check | 1 | 1 | **No**: no code reads it. The switch is the **Djibouti** check (`enable_djibouti`) in Payroll Africa Settings |
| CNSS Employee Rate | `cnss_employee_rate` | Percent | 4 | 2 | Yes (0 or empty → 2) |
| CNSS Employer Rate | `cnss_employer_rate` | Percent | 14 | 5 | Yes (0 or empty → 5) |
| CNSS Ceiling (DJF) | `cnss_ceiling` | Currency | 0 | 400,000 | Yes (0 or empty → 400,000) |
| Monthly Minimum Wage (DJF) | `minimum_wage` | Currency | 40000 | 40,000 | No |
| Tax-Free Threshold (DJF) | `pit_threshold` | Currency | 0 | 240,000 | No: 240,000 is hardcoded |
| Djibouti Tax Bands | `pit_bands` | Table (Djibouti PIT Band) | none | 4 rows (below) | No: brackets are hardcoded |

The JSON defaults (4 / 14, no ceiling) disagree with what `_create_djibouti_settings()` writes (2 / 5 / 400,000 / 240,000; `setup.py:3335-3360`). The setup docstring describes 2% / 5% as the "ISSA health branch" rates. The calculator docstring says "Employee ~4%, Employer ~12%". The calculator charges whatever is in the form, so check the rates you need are in **CNSS Employee Rate** and **CNSS Employer Rate**.

**PIT Bands child table (annual DJF amounts — divided by 12 for monthly PIT):**

| # | From Amount (DJF annual) | To Amount (DJF annual) | Rate |
|---|---|---|---|
| 1 | 0 | 240,000 | 0% |
| 2 | 240,001 | 600,000 | 10% |
| 3 | 600,001 | 1,200,000 | 20% |
| 4 | 1,200,001 | 0 (unlimited) | 30% |

## How PIT is computed

`DjiboutiCalculator.compute()` (`calculators/djibouti.py:12-27`) and `_compute_pit()` (`djibouti.py:29-39`):

1. CNSS base = min(gross, `cnss_ceiling`). CNSS Employee = base × `cnss_employee_rate`; CNSS Employer = base × `cnss_employer_rate`.
2. Monthly taxable = max(gross − CNSS Employee, 0). Annual = monthly taxable × 12.
3. If annual ≤ 240,000, PIT = 0. Otherwise apply the hardcoded brackets 240,000–600,000 @ 10%, 600,000–1,200,000 @ 20%, above 1,200,000 @ 30%, then divide by 12.

The `pit_bands` table and `pit_threshold` are never read. **PIT** has **Variable Based On Taxable Salary** ticked. When the calculator's PIT is > 0, it overwrites the HRMS value on the slip (`engine/salary_slip.py:94-99`). When it is 0, the calculator returns no PIT key, so the HRMS value from the slab "Djibouti PIT 2026" stays. That slab uses the same annual bands, so it should also be 0.

> **Unverified:** there are no Djibouti slips, so the "PIT 0 → slab value kept" path was not observed on a real slip.

## Worked examples

Settings in force (live): CNSS 2% / 5%, ceiling 400,000. All figures come from `payroll_africa.api.calculate_deductions` (country `Djibouti`) on this site.

| Line (DJF) | Gross 50,000 | Gross 150,000 | Gross 500,000 |
|---|---|---|---|
| CNSS Employee | 1,000.00 | 3,000.00 | 8,000.00 (ceiling 400,000 × 2%) |
| Annual taxable | 588,000 | 1,764,000 | 5,904,000 |
| PIT | 2,900.00 | 27,100.00 | 130,600.00 |
| Employee total | 3,900.00 | 30,100.00 | 138,600.00 |
| Net pay | 46,100.00 | 119,900.00 | 361,400.00 |
| CNSS Employer | 2,500.00 | 7,500.00 | 20,000.00 |

Gross 150,000, step by step: (600,000 − 240,000) × 10% = 36,000; 600,000 × 20% = 120,000; (1,764,000 − 1,200,000) × 30% = 169,200. Annual 325,200 ÷ 12 = 27,100.

## Salary structure and components created by setup

`setup_djibouti()` (`setup.py:3327`) creates the settings, the components below, the slab "Djibouti PIT 2026" (DJF, the four annual bands) and the structure **"Djibouti Payroll Template"** (DJF). See [Salary components and structures](../reference/salary-components-and-structures.md).

| Component | Abbr | Type | Exempted from income tax | Variable based on taxable salary |
|---|---|---|---|---|
| PIT | PIT | Deduction | No | Yes |
| CNSS Employee | CNSSe | Deduction | Yes | No |
| CNSS Employer | CNSSr | Employer Contribution | No | No |

**PIT**, **CNSS Employee** and **CNSS Employer** are shared Salary Components. Other countries' setups (e.g. Mauritania, Comoros) create the same names.

## Reports

- [Djibouti CNSS Remittance](../reports/djibouti-cnss-remittance.md)
- [Djibouti IRPP Return](../reports/djibouti-irpp-return.md)
- Cross-country: [Statutory Deductions Summary](../reports/statutory-deductions-summary.md), [Employer Contributions](../reports/employer-contributions.md)

## Edge cases and known limitations

### Tax bands and threshold on the form do nothing

- **Where:** `djibouti.py:32-35`.
- **Detail:** to change PIT you must change code.

### The CNSS ceiling cannot be switched off

- **Where:** `djibouti.py:15`.
- **Detail:** `cnss_ceiling or 400000` turns 0 into 400,000. The JSON default (0) suggests "no ceiling", but the calculator applies 400,000.

### Rate fields cannot be 0

- **Where:** `djibouti.py:18-19`.
- **Detail:** a rate of 0 falls back to 2 / 5.

### JSON defaults and setup values disagree

- **Detail:** see the [Settings](#settings) section.

### Not removed on uninstall

- **Where:** `setup.py:4412-4424`.
- **Detail:** `before_uninstall` does not list "Djibouti Payroll Template", so the structure is left behind.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary slip custom fields](../reference/salary-slip-custom-fields.md)
- [Ethiopia](ethiopia.md), [Eritrea](eritrea.md), [Somalia](somalia.md)
