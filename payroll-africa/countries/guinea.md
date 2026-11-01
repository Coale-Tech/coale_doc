---
title: Guinea
order: 230
---

Guinea (Conakry) uses the Guinean franc (GNF). `GuineaCalculator` (`calculators/guinea.py`) computes seven components:

- INSS pension (employee and employer)
- INSS family allowances (employer)
- work injury insurance (employer, flat rate)
- AMO health insurance (employee and employer)
- personal income tax (`PIT`)

All INSS and AMO components share a contribution base capped at the **fixed statutory ceiling of GNF 2,500,000/month**. Work injury insurance is also applied to this capped base. PIT is computed on gross minus employee INSS/AMO deductions, annualised, using hardcoded brackets from 0% to 40%.

## Statutory deductions

| Salary Component | Payer | Basis | Rate / threshold / cap | Settings field |
|---|---|---|---|---|
| INSS Pension Employee | Employee | `min(gross, inss_ceiling)` | 5% | `inss_pension_employee_rate` (fallback 5) |
| INSS Pension Employer | Employer | same base | 1.5% | `inss_pension_employer_rate` (fallback 1.5) |
| INSS Family Allowances | Employer | same base | 6% | `inss_family_rate` (fallback 6) |
| Work Injury Insurance | Employer | same base | 4% flat (all risk classes) | hardcoded; `work_injury_risk_class` informational only |
| AMO Health Employee | Employee | same base | 0% | `amo_employee_rate` (fallback 0) |
| AMO Health Employer | Employer | same base | 6.5% | `amo_employer_rate` (fallback 6.5) |
| PIT | Employee | `gross − INSS Pension Employee − AMO Health Employee`, × 12 | 0% up to GNF 1,200,000/yr, then 5–40% | `pit_bands` (read first; falls back to hardcoded when empty) |

Sources: cnss.gov.gn/cotisations-sociales-employeurs; walirh.com 2026; mahkano 2026.

The ceiling is `inss_ceiling or 2500000` (`guinea.py`). The `8 × minimum wage` formula has been removed; the ceiling is fixed at GNF 2,500,000/month as a statutory amount, independent of the SMIG.

## Settings

**Guinea Payroll Settings** is a Single DocType at `/app/guinea-payroll-settings`. The engine applies Guinea deductions only when **Enable Payroll Africa** (`enabled`) and **Guinea** (`enable_guinea`) are both ticked in [Payroll Africa Settings](../reference/payroll-africa-settings.md).

![Guinea Payroll Settings form with INSS, AMO, PIT and tax band sections](../images/guinea-01-settings.png)

| Section | Label | Fieldname | Type | DocType default | Read by calculator |
|---|---|---|---|---|---|
| — | Effective From | `effective_from` | Date | 2025-01-01 | No |
| — | Enabled | `enabled` | Check | 1 | No |
| INSS | INSS Pension Employee Rate | `inss_pension_employee_rate` | Percent | **5** | Yes |
| INSS | INSS Pension Employer Rate | `inss_pension_employer_rate` | Percent | **1.5** | Yes |
| INSS | Monthly Minimum Wage (GNF) | `minimum_wage` | Currency | **550,000** | No (for reference) |
| INSS | INSS Contribution Ceiling (GNF/month) | `inss_ceiling` | Currency | **2,500,000** | Yes (contribution base cap) |
| INSS | INSS Family Allowances Rate (Employer) | `inss_family_rate` | Percent | **6** | Yes |
| INSS | Work Injury Risk Class | `work_injury_risk_class` | Int | 1 | Informational only |
| AMO Health Insurance | AMO Health Employee Rate | `amo_employee_rate` | Percent | **0** | Yes |
| AMO Health Insurance | AMO Health Employer Rate | `amo_employer_rate` | Percent | **6.5** | Yes |
| PIT | Tax-Free Threshold (GNF Annual) | `tax_free_threshold` | Currency | 1,200,000 | Yes (fallback path) |
| Guinea Tax Bands | Guinea Tax Bands | `pit_bands` | Table (Guinea PIT Band) | — | Yes (primary) |

**`inss_ceiling`** description: "Fixed statutory INSS ceiling: GNF 2,500,000/month (not 8x minimum wage)."

**`work_injury_risk_class`** description: "Informational only — work injury is 4% flat for all classes (cnss.gov.gn 2026)."

**Guinea PIT Band** columns: From Amount, To Amount (Currency, 0 = no limit), Rate (%). Rows seeded by `setup.py`:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 1,200,000 | 0 |
| 1,200,000 | 3,000,000 | 5 |
| 3,000,000 | 6,000,000 | 12 |
| 6,000,000 | 12,000,000 | 20 |
| 12,000,000 | 24,000,000 | 30 |
| 24,000,000 | 0 | 40 |

## How income tax is computed

1. Taxable pay is `max(gross − INSS Pension Employee − AMO Health Employee, 0)`. Since AMO employee is 0%, taxable = `gross − INSS Pension Employee` in practice.
2. Annual taxable pay is the monthly figure × 12. At GNF 1,200,000 or less, PIT is 0.
3. Tax is charged on each slice: 5% from 1,200,000 to 3,000,000; 12% to 6,000,000; 20% to 12,000,000; 30% to 24,000,000; and 40% above that.
4. Monthly PIT = annual tax ÷ 12. The `PIT` row is returned only when it is above 0.

## Worked examples

Computed with the statutory rates above (ceiling GNF 2,500,000, SMIG 550,000 for reference only, AMO employee 0%).

| Gross (GNF) | Pension Emp | Pension Empr | Family | Work Injury | AMO Emp | AMO Empr | PIT | Net pay | Cost to company |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 500,000 | 25,000 | 7,500 | 30,000 | 20,000 | 0 | 32,500 | 34,500 | 440,500 | 590,000 |
| 2,000,000 | 100,000 | 30,000 | 120,000 | 80,000 | 0 | 130,000 | 407,500 | 1,492,500 | 2,360,000 |
| 5,000,000 | 125,000 | 37,500 | 150,000 | 100,000 | 0 | 162,500 | 1,587,500 | 3,287,500 | 5,450,000 |

**500,000:** base = 500,000 (below ceiling). Pension emp = 5% × 500,000 = 25,000. Taxable = 475,000 → annual = 5,700,000. PIT = 1,800,000 × 5% + 2,700,000 × 12% = 90,000 + 324,000 = 414,000 ÷ 12 = **34,500**.

**2,000,000:** base = 2,000,000. Pension emp = 100,000. Taxable = 1,900,000 → annual = 22,800,000. PIT = 1,800,000 × 5% + 3,000,000 × 12% + 6,000,000 × 20% + 10,800,000 × 30% = 90,000 + 360,000 + 1,200,000 + 3,240,000 = 4,890,000 ÷ 12 = **407,500**.

**5,000,000:** base is capped at 2,500,000. Work injury = 4% × 2,500,000 = 100,000. Pension emp = 5% × 2,500,000 = 125,000. Taxable = 5,000,000 − 125,000 = 4,875,000 → annual = 58,500,000. PIT = 1,800,000 × 5% + 3,000,000 × 12% + 6,000,000 × 20% + 12,000,000 × 30% + 34,500,000 × 40% = 90,000 + 360,000 + 1,200,000 + 3,600,000 + 13,800,000 = 19,050,000 ÷ 12 = **1,587,500**.

## Salary structure and components created by setup

`setup_guinea()` (`setup.py`) does four things:

1. Runs `_create_guinea_settings()` — skips if `pit_bands` already has rows.
2. Upserts the salary components (PIT, INSS Pension Employee, INSS Pension Employer, INSS Family Allowances, Work Injury Insurance, AMO Health Employee, AMO Health Employer).
3. Creates the Income Tax Slab **Guinea PIT 2026** (GNF, same 6 bands).
4. Creates the **Guinea Payroll Template** (GNF, Monthly).

## Reports

- [Guinea INSS Remittance](../reports/guinea-inss-remittance.md)
- [Guinea PIT Return](../reports/guinea-pit-return.md)

## Edge cases and known limitations

1. **Band table.** `pit_bands` is read and takes priority. The hardcoded brackets are used only when the table is empty.
2. **Work injury base.** Work injury insurance is applied to the capped contribution base.
3. **Zero PIT.** When PIT is 0, no `PIT` key is returned; the structure's `PIT` row keeps whatever HRMS computed.
   > **Unverified:** that HRMS value on a real Guinea slip.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Countries](README.md)
