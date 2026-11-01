---
title: DR Congo
order: 140
---

The Democratic Republic of the Congo (DRC) is supported by `DRCCalculator` (`calculators/drc.py`) and paid in Congolese francs (CDF). The calculator computes the employee and employer INSS pension contributions and four employer-only charges: INSS occupational risks, INSS family benefits, INPP and ONEM. It does **not** compute income tax. PAYE/IPR comes from the standard HRMS Income Tax Slab **DRC PAYE 2025**, which setup creates. The sample company for DR Congo (`CoaleTech DRC`) has employees and submitted March 2026 slips, so the worked example below includes a real salary slip.

The country's registry key is the Frappe Country name **`Congo, The Democratic Republic of the`**. That exact string is used in `COUNTRY_MAP` and `SETTINGS_MAP` (`engine/registry.py:11,71`), in `COUNTRY_FIELD_MAP` (`boot.py:14`, flag `enable_drc`), in the `payroll_country` field and as the `country` argument of `calculate_deductions`. **Congo** on its own is the Republic of the Congo (Brazzaville). It is a separate country with its own calculator, settings and page: see [Congo](congo.md).

## Statutory deductions

| Component (as created) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| PAYE CD | Employee | gross − INSS Pension Employee CD (monthly CDF) | `paye_bands` rows: 3%/15%/30%/40%; hardcoded fallback matches seeded bands | `paye_bands` |
| INSS Pension Employee CD | Employee | Gross pay, no ceiling | `gross × inss_pension_employee_rate / 100` (live 5%) | `inss_pension_employee_rate` |
| INSS Pension Employer CD | Employer | Gross pay, no ceiling | live 5% | `inss_pension_employer_rate` |
| INSS Occupational Risks CD | Employer | Gross pay, no ceiling | live 1.5% | `inss_occupational_risks_rate` |
| INSS Family Benefits CD | Employer | Gross pay, no ceiling | live 6.5% | `inss_family_benefits_rate` |
| INPP CD | Employer | Gross pay, no ceiling | live 3% | `inpp_rate` |
| ONEM CD | Employer | Gross pay, no ceiling | live 0.2% | `onem_rate` |

Employer-only rows are added to the slip's **Deductions** table with `do_not_include_in_total = 1` and `statistical_component = 1`, so they do not reduce net pay (`engine/salary_slip.py:83-121`). See [Employer contributions](../workflows/employer-contributions.md).

## Settings

**DRC Payroll Settings** is a single DocType in the Payroll Africa module. Open it at `/desk/drc-payroll-settings`.

![DRC Payroll Settings form with the four PAYE band rows](../images/drc-01-settings.png)

On this site the form's Currency fields show the site default currency symbol (`Sh`). The stored values are CDF amounts.

| Label | Fieldname | Type | Default | Live value | Description |
|---|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | 2025-01-01 | — |
| Enabled | `enabled` | Check | 1 | 1 | No code reads this field. The switch that takes effect is **Payroll Africa Settings > Enable DRC** (`enable_drc`). |
| **INSS Pension** section | | | | | |
| Employee Rate | `inss_pension_employee_rate` | Percent | 5 | 5 | INSS pension employee contribution rate (% of gross) |
| Employer Rate | `inss_pension_employer_rate` | Percent | 5 | 5 | INSS pension employer contribution rate (% of gross) |
| **INSS Other Contributions** section | | | | | |
| Occupational Risks Rate | `inss_occupational_risks_rate` | Percent | 1.5 | 1.5 | INSS occupational risks employer contribution rate (% of gross) |
| Family Benefits Rate | `inss_family_benefits_rate` | Percent | 6.5 | 6.5 | INSS family benefits employer contribution rate (% of gross) |
| **INPP (Professional Training)** section | | | | | |
| INPP Rate | `inpp_rate` | Percent | 3 | 3 | INPP professional training employer contribution rate (% of gross) |
| **ONEM (Employment Office)** section | | | | | |
| ONEM Rate | `onem_rate` | Percent | 0.2 | 0.2 | ONEM employment office employer contribution rate (% of gross) |
| **PAYE/IPR** section | | | | | |
| PAYE Bands | `paye_bands` | Table (DRC PAYE Band) | — | 4 rows | Read by `_compute_ipr` and applied to monthly taxable CDF. Editing this table changes PAYE on new slips. |

**DRC PAYE Band** columns: **From Amount** (`from_amount`, Currency, required), **To Amount** (`to_amount`, Currency, required; 0 means no upper limit) and **Rate (%)** (`rate`, Percent, required).

Seeded rows (`setup.py:1296-1301`), identical to the live site:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 162,000 | 3 |
| 162,001 | 1,800,000 | 15 |
| 1,800,001 | 3,600,000 | 30 |
| 3,600,001 | 0 (no limit) | 40 |

## How income tax is computed

The calculator computes all seven rows: six INSS/INPP/ONEM contributions and PAYE/IPR directly.

The six INSS/INPP/ONEM rows (lines 17-43 of `drc.py`) each equal `gross × rate / 100` with no ceiling.

PAYE/IPR is computed by `_compute_ipr` (lines 46-73):

1. **Taxable** = gross − INSS Pension Employee CD.
2. The `paye_bands` table is read when it contains rows (live: four seeded rows). Bands are applied to the **monthly** taxable amount directly (not annualised):

   | From (CDF/month) | To | Rate |
   |---|---|---|
   | 0 | 162,000 | 3% |
   | 162,001 | 1,800,000 | 15% |
   | 1,800,001 | 3,600,000 | 30% |
   | 3,600,001 | no limit | 40% |

3. The hardcoded fallback uses the same four bands.

**PAYE CD** (`setup.py:1346`) is a Deduction with `variable_based_on_taxable_salary = 0`. HRMS does **not** compute PAYE from the Income Tax Slab; the calculator amount is used directly. Setup still creates **DRC PAYE 2025** (`setup.py:1385-1396`) — a draft income-tax slab with the same four bands — but it has no effect on PAYE calculations from Phase-1 onwards.

## Worked examples

### Calculator API output

These figures come from `payroll_africa.api.calculate_deductions` with **country** = `Congo, The Democratic Republic of the`. Live settings: employee 5%, employer 5%, occupational risks 1.5%, family benefits 6.5%, INPP 3%, ONEM 0.2%. PAYE is computed from `paye_bands` (monthly CDF, taxable = gross − INSS Pension Employee CD).

| Gross (CDF) | INSS Pension Employee | INSS Pension Employer | INSS Occ. Risks | INSS Family Benefits | INPP | ONEM | PAYE CD | Employee total | Net (after PAYE) |
|---|---|---|---|---|---|---|---|---|---|
| 500,000 | 25,000 | 25,000 | 7,500 | 32,500 | 15,000 | 1,000 | 51,809.85 | 76,809.85 | 423,190.15 |
| 800,000 | 40,000 | 40,000 | 12,000 | 52,000 | 24,000 | 1,600 | 94,559.85 | 134,559.85 | 665,440.15 |
| 2,000,000 | 100,000 | 100,000 | 30,000 | 130,000 | 60,000 | 4,000 | 280,559.55 | 380,559.55 | 1,619,440.45 |
| 2,500,000 | 125,000 | 125,000 | 37,500 | 162,500 | 75,000 | 5,000 | 423,059.55 | 548,059.55 | 1,951,940.45 |
| 5,000,000 | 250,000 | 250,000 | 75,000 | 325,000 | 150,000 | 10,000 | 1,250,559.15 | 1,500,559.15 | 3,499,440.85 |

Worked PAYE at 800,000: taxable = 800,000 − 40,000 = 760,000. From `paye_bands`: 162,000 × 3% + (760,000 − 162,001) × 15% = 4,860 + 89,699.85 = **94,559.85**.

### Real salary slip (March 2026)

Slip `Sal Slip/None/00045` for employee HR-EMP-00050 of the sample company for DR Congo. This slip was computed **before Phase-1** when PAYE CD had `variable_based_on_taxable_salary = 1` and HRMS used **DRC PAYE 2025** Income Tax Slab. Details:

- **Period:** 2026-03-01 to 2026-03-31, CDF, submitted.
- **Salary Structure:** `Demo Payroll - Congo, The Democratic Republic of the`.
- **Base salary:** 800,000 CDF/month.

![Salary slip for DR Congo, Earnings and Deductions tab](../images/drc-02-salary-slip.png)

| Row | Amount (CDF) | In totals |
|---|---|---|
| Basic Salary (earning) | 800,000 | Yes |
| PAYE CD | 244,468 | Yes (HRMS slab, pre-Phase-1) |
| INSS Pension Employee CD | 40,000 | Yes |
| INSS Pension Employer CD | 40,000 | No (statistical) |
| INSS Occupational Risks CD | 12,000 | No (statistical) |
| INSS Family Benefits CD | 52,000 | No (statistical) |
| INPP CD | 24,000 | No (statistical) |
| ONEM CD | 1,600 | No (statistical) |
| **Total Deduction** | **284,468** | |
| **Net Pay** | **515,532** | |

The PAYE of 244,468 (30.6% of gross) was produced by HRMS applying the DRC PAYE 2025 slab to the annualised taxable income. New slips computed by the calculator give 94,559.85 at 800,000 gross (see API output above).

> **Unverified:** The exact HRMS derivation of the 2,694,560.03 annual tax figure (projected earnings, prior-month tax and the slab's handling of the `x,xx1` band starts) was not reproduced.


## Salary structure and components created by setup

`setup_drc()` (`setup.py:1270-1279`) runs from `setup._run_setup()` on install and on every migrate. It makes four calls:

1. `_create_drc_settings()` (`setup.py:1282-1306`) seeds the settings above, **only if `paye_bands` is empty**. It seeds `onem_rate = 0.5` (comment "Ministerial Order, Aug 2025"), but this site keeps 0.2 because its bands already existed.
2. `_create_drc_salary_components()` (`setup.py:1309-1382`) upserts the components:

| Component | Abbr | Type | Flags |
|---|---|---|---|
| PAYE CD | PAYECD | Deduction | `variable_based_on_taxable_salary` 0 |
| INSS Pension Employee CD | INSSeCD | Deduction | `exempted_from_income_tax` 1 |
| INSS Pension Employer CD | INSSrCD | Employer Contribution | — |
| INSS Occupational Risks CD | INSSORCD | Employer Contribution | — |
| INSS Family Benefits CD | INSSFBCD | Employer Contribution | — |
| INPP CD | INPPCD | Employer Contribution | — |
| ONEM CD | ONEMCD | Employer Contribution | — |

3. `_create_drc_income_tax_slab()` creates **DRC PAYE 2025** (CDF, 2025-01-01, same four bands).
4. `_create_salary_structure("DRC Payroll Template", "CDF", [...])` (`setup.py:371-427`) creates **DRC Payroll Template**. It is active, Monthly, currency CDF, with earning Basic Salary (formula `base`) and the seven components above as deduction rows. On this site it is a draft and belongs to the site's default company, not the DR Congo company (see limitations).

See [Salary components and structures](../reference/salary-components-and-structures.md).

## Reports

- [DRC Unified Declaration](../reports/drc-unified-declaration.md)

## Edge cases and known limitations

1. **No defaults in the calculator.** Every rate is read as `flt(self.settings.<field>)` with no fallback default (`calculators/drc.py:9`). If **DRC Payroll Settings** cannot be loaded, `get_calculator` passes an empty `frappe._dict` (`engine/registry.py:140-142`) and every DRC contribution is 0. Other countries' calculators fall back to hardcoded rates in that case.
2. **No INSS ceiling.** All six contributions (INSS, INPP, ONEM) apply to the full gross, with no cap field.
3. **Template structure on the wrong company.** `_create_salary_structure` uses the site default company (`setup.py:391`). Here **DRC Payroll Template** (CDF) belongs to the Kenya sample company. Expected: the DRC company. Actual: the default company. The live DRC employees use a separate demo structure instead.
4. **Registry key.** Setting `payroll_country` to "Congo" selects the Brazzaville calculator, not DRC. Use `Congo, The Democratic Republic of the`.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Congo (Brazzaville)](congo.md)
- [Countries](README.md)
