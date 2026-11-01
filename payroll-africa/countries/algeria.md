---
title: Algeria
order: 10
---

Algeria uses the Algerian Dinar (DZD). The calculator covers CNAS (Caisse Nationale des Assurances Sociales) social-security contributions and IRG/PIT (Impôt sur le Revenu Global) progressive income tax. The tax year runs 1 January to 31 December. A `training_tax_rate` field is present in the DocType but **not applied by the calculator** — see edge cases.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| CNAS Employee | Employee | Gross pay | 9 % of gross (no cap) | `cnas_employee_rate` |
| CNAS Employer | Employer | Gross pay | 25 % of gross (no cap) | `cnas_employer_rate` |
| PIT | Employee | Monthly taxable (gross minus CNAS employee) | Progressive 0–35 % on annualised taxable income | `pit_bands` (annual DZD) |

## Settings

**Algeria Payroll Settings** is a singleton DocType. Navigate to `/desk/algeria-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Algeria deductions are active |
| CNAS Employee Rate | `cnas_employee_rate` | Percent | 9 | Employee CNAS rate on gross salary |
| CNAS Employer Rate | `cnas_employer_rate` | Percent | 25 | Employer CNAS rate (CLEISS 2024: breakdown 11.5+1.25+11+0.25+1 = 25 %) |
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
3. **Apply brackets** — reads from `pit_bands` table if populated; falls back to inline hardcoded brackets if the table is empty.
4. Return `tax_annual ÷ 12`.

## Worked examples

Default settings: `cnas_employee_rate = 9 %`, `cnas_employer_rate = 25 %`. No salary slips exist; figures from manual calculation.

### Example 1 — DZD 30,000 gross

| Component | Calculation | Amount (DZD/month) |
|---|---|---|
| CNAS Employee | 30,000 × 9 % | 2,700.00 |
| CNAS Employer | 30,000 × 25 % | 7,500.00 |
| taxable | 30,000 − 2,700 | 27,300 |
| annual taxable | 27,300 × 12 | 327,600 |
| PIT: 0–240k=0, 240–327.6k×23% = 20,148 ÷ 12 | | **1,679.00** |

### Example 2 — DZD 60,000 gross

| Component | Calculation | Amount (DZD/month) |
|---|---|---|
| CNAS Employee | 60,000 × 9 % | 5,400.00 |
| CNAS Employer | 60,000 × 25 % | 15,000.00 |
| taxable | 54,600 |
| annual taxable | 655,200 |
| PIT: 0–240k=0, 240–480k×23%=55,200, 480–655.2k×27%=47,304 = 102,504 ÷ 12 | | **8,542.00** |

### Example 3 — DZD 120,000 gross

| Component | Calculation | Amount (DZD/month) |
|---|---|---|
| CNAS Employee | 120,000 × 9 % | 10,800.00 |
| CNAS Employer | 120,000 × 25 % | 30,000.00 |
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

1. **`training_tax_rate` is not applied** — The DocType field `training_tax_rate` (default 1 %) is stored but never read by `calculators/algeria.py`. No `Training Tax` salary component is created by `setup.py`. The field is effectively unused in the current calculator.

2. **`setup.py` effective date is 2024** — `_create_algeria_settings()` sets `effective_from = "2024-01-01"` although the DocType JSON default says `2025-01-01`. The seeded record will show 2024.

3. **No Algeria employees on site** — No salary slips exist. All figures are from manual calculation.

4. **FNPOS (Fonds National de Péréquation des Oeuvres Sociales)** — An additional 0.5 % charge exists under the "Fonds des Oeuvres Sociales" column in the CLEISS table, financed separately and NOT included in the 25 % employer total. It is not modelled in this calculator.

5. **LF 2025 IRG bracket change** — Sources conflict: dzcompta.cloud describes a new 4-bracket scale effective 1 January 2025 (annual: 0–360,000 @ 0 %; 360,001–1,440,000 @ 23 %; 1,440,001–4,320,000 @ 27 %; > 4,320,000 @ 30 %). However the Almawarid platform (citing the DGI) states the original 6-bracket structure remains in force with an additional exemption for taxable salary ≤ 30,000 DA/month. The DGI primary source (mfdgi.gov.dz) was inaccessible at time of review. **The brackets in this implementation are unchanged** (original 6-bracket LF 2024 scale); the effective 30,000 DA monthly exemption is also not yet implemented.

> **Unverified:** the IRG bracket scale. Two sources (dzcompta.cloud, lamacta.com) describe a new 4-bracket scale from Finance Law 2025 (annual 0–360,000 @0 %, to 1,440,000 @23 %, to 4,320,000 @27 %, above @30 %). A third (Almawarid, updated Oct 2026, citing the DGI page) gives the older 6-bracket scale (annual 0–240,000 @0 %, then 23 %, 27 %, 30 %, 33 %, 35 %) with a 30,000 DA/month exemption. The DGI page itself timed out, so the conflict is unresolved and the calculator keeps its existing bands. Check the current text on mfdgi.gov.dz before relying on the IRG figures.

6. **LF 2025 abatement** — dzcompta.cloud and Almawarid both describe a 40 % abatement on the computed IRG (floor DZD 1,000/month, cap DZD 1,500/month). This is consistent with an additional allowance rule, not a bracket change.

> **Unverified:** the IRG abatement is not implemented. Almawarid (citing the DGI) describes it as 40 % of the tax, with a floor of 1,000 DA and a cap of 1,500 DA per month, plus smoothing between 30,001 and 35,000 DA. Confirm against the DGI page before adding an abatement step after `_compute_pit`.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
