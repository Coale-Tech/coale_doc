---
title: Algeria
order: 10
---

Algeria uses the Algerian Dinar (DZD). The calculator covers CNAS (Caisse Nationale des Assurances Sociales) social-security contributions and IRG/PIT (Impôt sur le Revenu Global) progressive income tax. The tax year runs 1 January to 31 December. A `training_tax_rate` field is present in the DocType but **not applied by the calculator** — see edge cases.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| CNAS Employee | Employee | Gross pay | 9 % of gross (no cap) | `cnas_employee_rate` |
| CNAS Employer | Employer | Gross pay | 26 % of gross (no cap; see edge case) | `cnas_employer_rate` |
| PIT | Employee | Monthly taxable (gross minus CNAS employee) | Progressive 0–35 % on annualised taxable income | `pit_bands` (annual DZD) |

## Settings

**Algeria Payroll Settings** is a singleton DocType. Navigate to `/desk/algeria-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Algeria deductions are active |
| CNAS Employee Rate | `cnas_employee_rate` | Percent | 9 | Employee CNAS rate on gross salary |
| CNAS Employer Rate | `cnas_employer_rate` | Percent | 25.5 | Employer CNAS rate — **see edge case** |
| CNAS Ceiling (DZD) | `cnas_ceiling` | Currency | 0 | Monthly gross cap for CNAS (0 = uncapped) |
| Training Tax Rate | `training_tax_rate` | Percent | 1 | Vocational training levy rate — **not read by calculator** |
| Algeria Tax Bands | `pit_bands` | Table → Algeria PIT Band | (see below) | Progressive IRG brackets (annual DZD) |

### PIT Bands child table — seeded rows

Seeded by `setup.py:_create_algeria_settings()` (effective 2024-01-01):

| From (DZD/year) | To (DZD/year) | Rate % |
|---|---|---|
| 0 | 240,000 | 0 |
| 240,001 | 480,000 | 23 |
| 480,001 | 960,000 | 27 |
| 960,001 | 1,920,000 | 30 |
| 1,920,001 | 3,840,000 | 33 |
| 3,840,001 | 0 (unbounded) | 35 |

## How PIT is computed

`calculators/algeria.py:_compute_pit()`:

1. **Taxable income** — `max(gross − cnas_emp, 0)`.
2. **Annualise** — `taxable × 12`.
3. **Apply brackets** — if annual ≤ 240,000 → 0; otherwise iterates the brackets table.
4. Return `tax_annual ÷ 12`.

Note: the calculator does **not** read `pit_bands` from settings — it uses inline hardcoded brackets in `_compute_pit()`. The `pit_bands` table is created for reference and HRMS Income Tax Slab linkage only.

## Worked examples

Default settings: `cnas_employee_rate = 9 %`, `cnas_employer_rate = 26 %` (setup.py value; not 25.5 % DocType default). No salary slips exist; figures from manual calculation.

### Example 1 — DZD 30,000 gross

| Component | Calculation | Amount (DZD/month) |
|---|---|---|
| CNAS Employee | 30,000 × 9 % | 2,700.00 |
| CNAS Employer | 30,000 × 26 % | 7,800.00 |
| taxable | 30,000 − 2,700 | 27,300 |
| annual taxable | 27,300 × 12 | 327,600 |
| PIT: 0–240k=0, 240–327.6k×23% = 20,148 ÷ 12 | | **1,679.00** |

### Example 2 — DZD 60,000 gross

| Component | Calculation | Amount (DZD/month) |
|---|---|---|
| CNAS Employee | 60,000 × 9 % | 5,400.00 |
| CNAS Employer | 60,000 × 26 % | 15,600.00 |
| taxable | 54,600 |
| annual taxable | 655,200 |
| PIT: 0–240k=0, 240–480k×23%=55,200, 480–655.2k×27%=47,304 = 102,504 ÷ 12 | | **8,542.00** |

### Example 3 — DZD 120,000 gross

| Component | Calculation | Amount (DZD/month) |
|---|---|---|
| CNAS Employee | 120,000 × 9 % | 10,800.00 |
| CNAS Employer | 120,000 × 26 % | 31,200.00 |
| taxable | 109,200 |
| annual taxable | 1,310,400 |
| PIT: 0–240k=0, 240–480k×23%=55,200, 480–960k×27%=129,600, 960–1310.4k×30%=105,120 = 289,920 ÷ 12 | | **24,160.00** |

## Salary structure and components created by setup

`setup.py:setup_algeria()` creates:

- **Salary structure**: "Algeria Payroll Template" (currency DZD).
- **Income Tax Slab**: "Algeria IRG 2024" (DZD).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| PIT | PIT | Deduction | No | Yes |
| CNAS Employee | CNASE | Deduction | Yes | No |
| CNAS Employer | CNASR | Employer Contribution | No | No |

## Reports

- [Algeria CNAS Remittance](../reports/algeria-cnas-remittance.md)
- [Algeria PIT Return](../reports/algeria-pit-return.md)

## Edge cases and known limitations

1. **CNAS employer rate: DocType default 25.5 % vs. setup.py 26 %** — `algeria_payroll_settings.json:52` defaults `cnas_employer_rate` to **25.5 %** (matching the commonly cited blended rate), but `setup.py:3089` sets the live record to **26 %** and the calculator fallback (`calculators/algeria.py:30`, `or 26`) also uses 26 %. A DocType-default-only install will use 25.5 % instead of 26 %. The setup.py comment ("~25.5%") is inconsistent with the value it writes.

2. **`training_tax_rate` is not applied** — The DocType field `training_tax_rate` (default 1 %) is stored but never read by `calculators/algeria.py`. No `Training Tax` salary component is created by `setup.py`. The field is effectively unused in the current calculator.

3. **Calculator uses hardcoded brackets** — `_compute_pit()` does not read from `settings.pit_bands`; it uses inline `brackets` list. Updating the `pit_bands` table in the UI has no effect on calculations.

4. **`setup.py` effective date is 2024** — `_create_algeria_settings()` sets `effective_from = "2024-01-01"` although the DocType JSON default says `2025-01-01`. The seeded record will show 2024.

5. **No Algeria employees on site** — No salary slips exist. All figures are from manual calculation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
