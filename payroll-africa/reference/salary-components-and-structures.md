---
title: Salary Components and Structures
order: 30
---

Payroll Africa creates statutory salary components, salary structure templates and income tax slabs for every supported country in `after_install`, and again in `after_migrate` (each helper skips records that already exist). This page documents what is created, using Kenya as the main example. Values below were read from the sandbox site.

## Kenya salary components

Source: `setup.py: _create_kenya_salary_components()`

| Name | Abbr | Type | `exempted_from_income_tax` | `statistical_component` / `do_not_include_in_total` | P9A Tax Deduction Card Type | P10A Tax Deduction Card Type |
|------|------|------|----------------------------|------------------------------------------------------|-----------------------------|------------------------------|
| PAYE | PAYE | Deduction | 0 | 0 / 0 | PAYE Tax | PAYE Tax |
| NSSF Employee | NSSFe | Deduction | **1** (pre-tax) | 0 / 0 | E2 Defined Contribution Retirement Scheme | — |
| SHIF | SHIF | Deduction | **1** (pre-tax) | 0 / 0 | SHIF | SHIF |
| Housing Levy | AHL | Deduction | **1** (pre-tax) | 0 / 0 | Housing Levy | Affordable Housing Levy |
| NSSF Employer | NSSFr | **Employer Contribution** | 0 | **1 / 1** | — | — |
| Employer Housing Levy | AHLr | **Employer Contribution** | 0 | **1 / 1** | — | — |
| NITA | NITA | **Employer Contribution** | 0 | **1 / 1** | — | — |

**Key behaviours:**
- `PAYE` is computed by the **Kenya calculator** (not by an HRMS Income Tax Slab). The calculator applies the KRA annual progressive bands with a personal-relief credit and returns the monthly equivalent. `variable_based_on_taxable_salary = 0` for PAYE; the component amount is set directly by the engine.
- `NSSF Employee`, `SHIF` and `Housing Levy` have `exempted_from_income_tax = 1` so the Kenya calculator subtracts them from gross pay before computing taxable income.
- `NSSF Employer`, `Employer Housing Levy` and `NITA` are statistical: they appear on the slip but are left out of Total Deduction and net pay. See [Employer Contributions](../workflows/employer-contributions.md).

The site has 142 Salary Components, 68 of them of type Employer Contribution.

## Kenya income tax slab

Name: **Kenya PAYE 2025** (currency KES, effective from 2025-01-01)  
Source: `setup.py: _create_kenya_income_tax_slab()` via `_create_income_tax_slab()`

The slab is created at install/migrate time and remains in the database, but the **Kenya calculator** computes PAYE directly — the slab is not used in normal payroll processing. It may be linked on a Salary Structure Assignment for a manual override or as a fallback, but the engine never calls HRMS's slab-based tax computation for Kenya.

Monthly KRA bands as at 2025 (used by the calculator — bands are stored monthly in `Kenya Payroll Settings → PAYE Bands`):

| From (KES/month) | To (KES/month) | Rate |
|------------------|----------------|------|
| 0 | 24,000 | 10% |
| 24,001 | 32,333 | 25% |
| 32,334 | 500,000 | 30% |
| 500,001 | 800,000 | 32.5% |
| 800,001 | — | 35% |

Personal relief: KES 2,400/month, applied as a tax credit (subtracted from computed tax, floored at 0).

**NSSF caps (Year 4+):** Tier I = 6% × min(gross, 9,000), cap KES 540; Tier II = 6% × (gross − 9,000), cap KES 5,940. Combined employee NSSF cap KES 6,480/month. Employer mirrors employee.

## Kenya payroll template

Name: **Kenya Payroll Template** (`Salary Structure`)  
Currency: KES  
Payroll Frequency: Monthly  
Status on the sandbox: **Draft**, `is_active = Yes`, company = the site's default company

Earnings: **Basic Salary** (abbr `BS`), amount based on formula `base`.

Deductions table on the sandbox (in order): PAYE, NSSF Employee, NSSF Employer, SHIF, Housing Levy, Employer Housing Levy, NITA. The `employer_contributions` table is empty.

`_create_salary_structure()` (setup.py lines 371-427) adds components of type Employer Contribution to the structure's `employer_contributions` table when Salary Structure has one (it does in HRMS v16) and leaves them out otherwise; employee deductions go to `deductions`, all with amount 0 (the engine fills them on the slip).

> **Unverified:** why the sandbox template has the employer components in Deductions; see [Employer Contributions](../workflows/employer-contributions.md#salary-structure-template-and-employer-contributions).

The **Salary Structure** picker on a Salary Structure Assignment only offers structures that are submitted, active and belong to the assignment's company; the **Income Tax Slab** picker only offers submitted, enabled slabs in the assignment's currency (`salary_structure_assignment.js`). The templates are drafts on the default company, so copy one to each company, add your earnings, and submit it before assigning.

## Salary structure list

![Salary structure list showing country templates](../images/salary-structure-01-list.png)

The sandbox has 56 Salary Structures: 45 `<Country> Payroll Template` drafts (one per country that has a `_create_salary_structure()` call) and 11 submitted `Demo Payroll - <Country>` structures used by the sample companies.

## GL accounts on components

HRMS **Payroll Entry** will not book a salary slip whose component has no account for the company (`Please set account in Salary Component …`). Payroll Africa fills this in for you in `after_migrate` and whenever a Company is saved (`setup.ensure_component_accounts`):

- Only Earning and Deduction components used by the `<Country> Payroll Template` structures are covered, and only for companies whose country is a Payroll Africa country.
- Earnings post to the company's **Salary** expense account; deductions post to the company's **Default Payroll Payable Account**.
- Existing account rows are never changed. A company that has no `Salary` account or no default payroll payable account is skipped, so set those first and save the Company again.
- **Employer Contribution** and statistical components get no row: HRMS does not book them in the Payroll Entry journal entry. Employer contributions appear on the slip and in the reports, but you have to accrue them in the ledger yourself.

## Salary component list

The full list (142 components on the sandbox, newest first) includes the components created for every country:

![Salary Component list](../images/salary-component-01-list.png)

## Other countries: component naming

There is no single naming rule. Some countries get a country-code suffix to avoid clashing with Kenya's names; others reuse unsuffixed names, and several templates reuse the shared `PAYE` component. Examples from `setup.py` and the sandbox:

| Country | Template components |
|---------|---------------------|
| Uganda | PAYE UG, NSSF Employee UG, NSSF Employer UG, LST |
| Zambia | PAYE ZM, NAPSA Employee ZM, NAPSA Employer ZM, NHIMA Employee ZM, NHIMA Employer ZM |
| Tanzania | PAYE TZ, NSSF Employee TZ, NSSF Employer TZ, SDL, WCF |
| South Africa | PAYE, UIF Employee, UIF Employer, SDL |
| Ghana | PAYE, SSNIT Employee, SSNIT Employer, Tier 2 Pension Employer |

Because components are shared by name, a name such as `PAYE` or `SDL` is one record used by several countries; `_upsert_salary_component()` updates its flags each time a country's setup runs. Abbreviations must be unique, so some are stored with a suffix (for example `Skills Development Levy` is defined with abbreviation `SDL` in `setup.py` but is stored as `SDL_1` on the sandbox). The exact components per country are on each [country page](../countries/README.md).

## Income tax slabs

The sandbox has 45 Income Tax Slabs, all with effective date 2025-01-01 or 2026-01-01. `hooks.py` exports 21 of them as fixtures; all are created by `_create_income_tax_slab()` in `setup.py`. The Kenya PAYE 2025 slab exists but is not used at runtime; the Kenya calculator handles PAYE directly.

| Slab | Currency | Slab | Currency |
|------|----------|------|----------|
| Algeria IRG 2024 | DZD | Madagascar IRSA 2025 | MGA |
| Angola PAYE 2025 | AOA | Malawi PAYE 2025 | MWK |
| Benin ITS 2026 | XOF | Mali ITS 2025 | XOF |
| Botswana PAYE 2025 | BWP | Mauritania ITS 2026 | MRU |
| Burkina Faso IUTS 2026 | XOF | Mauritius PAYE 2026 | MUR |
| Burundi PAYE 2025 | BIF | Morocco IR 2025 | MAD |
| Cabo Verde IRPC 2026 | CVE | Mozambique PAYE 2025 | MZN |
| Comoros PIT 2026 | KMF | Namibia PAYE 2025 | NAD |
| Djibouti PIT 2026 | DJF | Niger ITS 2025 | XOF |
| DRC PAYE 2025 | CDF | Nigeria PAYE 2025 | NGN |
| Egypt IT 2025 | EGP | Rwanda PAYE 2025 | RWF |
| Eritrea PAYE 2026 | ERN | Senegal IR 2026 | XOF |
| Eswatini PAYE 2026 | SZL | Seychelles PAYE 2026 | SCR |
| Ethiopia PIT 2025 | ETB | Sierra Leone PAYE 2026 | SLE |
| Gambia PIT 2026 | GMD | South Africa PAYE 2025 | ZAR |
| Ghana PAYE 2025 | GHS | Sudan PIT 2025 | SDG |
| Guinea PIT 2026 | GNF | Tanzania PAYE 2025 | TZS |
| Guinea-Bissau IRPS 2026 | XOF | Togo IRPP 2026 | XOF |
| Ivory Coast ITS 2025 | XOF | Tunisia IRPP 2025 | TND |
| Kenya PAYE 2025 | KES | Uganda PAYE 2025 | UGX |
| Lesotho PAYE 2026 | LSL | Zambia PAYE 2025 | ZMW |
| Liberia PAYE 2026 | LRD | | |
| Libya PIT 2025 | LYD | | |

No slab exists for Cameroon, Central African Republic, Chad, Congo, Equatorial Guinea, Gabon, Sao Tome and Principe, Somalia, South Sudan or Zimbabwe. How income tax is handled for those countries is described on each country page.

## Related pages

- [Salary Slip Custom Fields](salary-slip-custom-fields.md)
- [Changing Statutory Rates](../workflows/changing-statutory-rates.md)
- [Adding a New Employee to a Country's Payroll](../workflows/adding-employee-to-payroll.md)
