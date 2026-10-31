---
title: DR Congo
order: 140
---

The Democratic Republic of the Congo (DRC) is supported by `DRCCalculator` (`calculators/drc.py`) and paid in Congolese francs (CDF). The calculator computes the employee and employer INSS pension contributions and four employer-only charges: INSS occupational risks, INSS family benefits, INPP and ONEM. It does **not** compute income tax. PAYE/IPR comes from the standard HRMS Income Tax Slab **DRC PAYE 2025**, which setup creates. The sample company for DR Congo (`CoaleTech DRC`) has employees and submitted March 2026 slips, so the worked example below includes a real salary slip.

The country's registry key is the Frappe Country name **`Congo, The Democratic Republic of the`**. That exact string is used in `COUNTRY_MAP` and `SETTINGS_MAP` (`engine/registry.py:11,71`), in `COUNTRY_FIELD_MAP` (`boot.py:14`, flag `enable_drc`), in the `payroll_country` field and as the `country` argument of `calculate_deductions`. **Congo** on its own is the Republic of the Congo (Brazzaville). It is a separate country with its own calculator, settings and page: see [Congo](congo.md).

## Statutory deductions

| Component (as created) | Who pays | Basis | Rate / cap as coded | Settings field |
|---|---|---|---|---|
| PAYE CD | Employee | Annual taxable salary, computed by HRMS | Income Tax Slab **DRC PAYE 2025**: 3% / 15% / 30% / 40% | None. The calculator ignores `paye_bands`. |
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
| PAYE Bands | `paye_bands` | Table (DRC PAYE Band) | — | 4 rows | Progressive IPR/PAYE tax bands (monthly amounts in CDF) |

**DRC PAYE Band** columns: **From Amount** (`from_amount`, Currency, required), **To Amount** (`to_amount`, Currency, required; 0 means no upper limit) and **Rate (%)** (`rate`, Percent, required).

Seeded rows (`setup.py:1296-1301`), identical to the live site:

| From Amount | To Amount | Rate (%) |
|---|---|---|
| 0 | 162,000 | 3 |
| 162,001 | 1,800,000 | 15 |
| 1,800,001 | 3,600,000 | 30 |
| 3,600,001 | 0 (no limit) | 40 |

No code reads `paye_bands`: `DRCCalculator` never touches it, and PAYE is computed from the Income Tax Slab. The table is for reference only, so changing it has no effect on slips.

## How income tax is computed

The calculator returns only the six INSS/INPP/ONEM rows. Each is `gross × rate / 100` with no ceiling (`calculators/drc.py:14-35`). Line 37 states: "PAYE/IPR is NOT computed here - HRMS handles it via Income Tax Slab".

PAYE therefore comes from HRMS:

1. **PAYE CD** is a Deduction component with **Variable Based On Taxable Salary** set (`setup.py:1312-1322`). HRMS treats it as the slip's income-tax component.
2. The employee's Salary Structure Assignment must name an Income Tax Slab. Setup creates **DRC PAYE 2025** (`setup.py:1385-1396`): currency CDF, effective from 2025-01-01, standard tax exemption 0, with the four bands shown below.
3. **INSS Pension Employee CD** is flagged **Exempted from Income Tax** (`setup.py:1324-1333`), so HRMS deducts it from taxable earnings before applying the slab.
4. HRMS annualises taxable earnings over the payroll period, applies the slab to the **annual** amount and spreads the tax over the remaining periods.

![Income Tax Slab DRC PAYE 2025 with four taxable salary slabs](../images/drc-03-income-tax-slab.png)

On this site the slab is still a **draft** (docstatus 0, "Submit this document to confirm"). It is nevertheless linked from the DRC Salary Structure Assignments, and the submitted March 2026 slips computed PAYE from it.

> **Unverified:** The PAYE Bands description says "monthly amounts in CDF", but HRMS applies Income Tax Slab bands to annual taxable income. The slab values (top band 40% above 3,600,001) therefore act as annual thresholds, and almost all income falls in the 40% band; see the example below. Confirm the intended DGI scale before going live.

## Worked examples

### Calculator output (no PAYE)

These figures come from `payroll_africa.api.calculate_deductions` run on the site with **country** = `Congo, The Democratic Republic of the`. Live settings: employee 5%, employer 5%, occupational risks 1.5%, family benefits 6.5%, INPP 3%, ONEM 0.2%. The API does not include PAYE, so **Net** is gross minus INSS employee only.

| Gross (CDF) | INSS Pension Employee CD | INSS Pension Employer CD | INSS Occupational Risks CD | INSS Family Benefits CD | INPP CD | ONEM CD | Employee total | Employer total | Net (before PAYE) | Cost to company |
|---|---|---|---|---|---|---|---|---|---|---|
| 500,000 | 25,000 | 25,000 | 7,500 | 32,500 | 15,000 | 1,000 | 25,000 | 81,000 | 475,000 | 581,000 |
| 800,000 | 40,000 | 40,000 | 12,000 | 52,000 | 24,000 | 1,600 | 40,000 | 129,600 | 760,000 | 929,600 |
| 2,000,000 | 100,000 | 100,000 | 30,000 | 130,000 | 60,000 | 4,000 | 100,000 | 324,000 | 1,900,000 | 2,324,000 |
| 5,000,000 | 250,000 | 250,000 | 75,000 | 325,000 | 150,000 | 10,000 | 250,000 | 810,000 | 4,750,000 | 5,810,000 |

### Real salary slip (March 2026)

Slip `Sal Slip/None/00045` for employee HR-EMP-00050 of the sample company for DR Congo. Details:

- **Period:** 2026-03-01 to 2026-03-31, CDF, submitted.
- **Salary Structure:** `Demo Payroll - Congo, The Democratic Republic of the`.
- **Salary Structure Assignment:** HR-SSA-26-03-00050, base 800,000, from 2026-01-01, Income Tax Slab **DRC PAYE 2025**.
- **Country:** `payroll_country` is empty on the assignment, so the country was resolved from the Company (`engine/hooks.py`; see [Country resolution](../getting-started/country-resolution.md)).

![Salary slip for DR Congo, Earnings and Deductions tab](../images/drc-02-salary-slip.png)

| Row | Amount (CDF) | In totals |
|---|---|---|
| Basic Salary (earning) | 800,000 | Yes |
| PAYE CD | 244,468 | Yes |
| INSS Pension Employee CD | 40,000 | Yes |
| INSS Pension Employer CD | 40,000 | No (statistical) |
| INSS Occupational Risks CD | 12,000 | No (statistical) |
| INSS Family Benefits CD | 52,000 | No (statistical) |
| INPP CD | 24,000 | No (statistical) |
| ONEM CD | 1,600 | No (statistical) |
| **Gross Pay** | **800,000** | |
| **Total Deduction** | **284,468** | |
| **Net Pay** | **515,532** | |

The INSS, INPP and ONEM rows match the 800,000 line of the calculator table. The HRMS income-tax fields on the slip are:

| Field | Value (CDF) |
|---|---|
| Annual taxable amount | 8,720,000 |
| Total income tax (year) | 2,694,560.03 |
| Current month income tax | 244,468.00 |
| Income tax deducted till date | 494,348.00 |
| Future income tax deductions | 2,200,212.03 |

PAYE of 244,468 is about 30.6% of gross. If the same four bands were applied to the **monthly** taxable pay of 760,000, the result would be 162,000 × 3% + (760,000 − 162,001) × 15% ≈ 94,560 (hand calculation).

> **Unverified:** The exact HRMS derivation of the 2,694,560.03 annual tax figure (projected earnings, prior-month tax and the slab's handling of the `x,xx1` band starts) was not reproduced.

## Salary structure and components created by setup

`setup_drc()` (`setup.py:1270-1279`) runs from `setup._run_setup()` on install and on every migrate. It makes four calls:

1. `_create_drc_settings()` (`setup.py:1282-1306`) seeds the settings above, **only if `paye_bands` is empty**. It seeds `onem_rate = 0.5` (comment "Ministerial Order, Aug 2025"), but this site keeps 0.2 because its bands already existed.
2. `_create_drc_salary_components()` (`setup.py:1309-1382`) upserts the components:

| Component | Abbr | Type | Flags |
|---|---|---|---|
| PAYE CD | PAYECD | Deduction | `variable_based_on_taxable_salary` 1 |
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

1. **No defaults in the calculator.** Every rate is read as `flt(self.settings.<field>)` with no fallback (`calculators/drc.py:14-34`). If **DRC Payroll Settings** cannot be loaded, `get_calculator` passes an empty `frappe._dict` (`engine/registry.py:140-142`) and every DRC contribution is 0. Other countries' calculators fall back to hardcoded rates in that case.
2. **No INSS ceiling.** All six contributions apply to the full gross, with no cap field.
3. **`paye_bands` is unused** (see Settings). Edit the Income Tax Slab, not the settings table, to change PAYE.
4. **Band period mismatch.** The settings say "monthly amounts in CDF", but the identical HRMS slab is applied annually (see the slip example). Expected: thresholds that match the period HRMS applies. Actual: monthly-looking thresholds applied to annual income.
5. **ONEM seed mismatch.** `setup.py:1294` seeds 0.5% while the DocType default and this site use 0.2%. Because setup only seeds empty settings (`setup.py:1285`), existing sites never receive the 0.5% rate. Check the current rate and set it in the form.
6. **Template structure on the wrong company.** `_create_salary_structure` uses the site default company (`setup.py:391`). Here **DRC Payroll Template** (CDF) belongs to the Kenya sample company. Expected: the DRC company. Actual: the default company. The live DRC employees use a separate demo structure instead.
7. **Registry key.** Setting `payroll_country` to "Congo" selects the Brazzaville calculator, not DRC. Use `Congo, The Democratic Republic of the`.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Slip custom fields](../reference/salary-slip-custom-fields.md)
- [Salary components and structures](../reference/salary-components-and-structures.md)
- [Salary Slip Africa Standard print format](../reference/salary-slip-africa-standard.md)
- [Congo (Brazzaville)](congo.md)
- [Countries](README.md)
