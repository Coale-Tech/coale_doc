---
title: Payroll Africa
order: 10
---

Payroll Africa automates statutory payroll deductions for **54 African countries** on top of Frappe HRMS. Instead of maintaining spreadsheets per country, you configure each country's tax bands and contribution rates in dedicated Settings DocTypes; the app then populates every Salary Slip's deduction rows automatically on save.

*Documented against payroll_africa 0.0.4 main.*

## How it works

When a Salary Slip is saved or submitted, Frappe's HRMS calls `apply_regional_deductions()`. Payroll Africa replaces the default HRMS Salary Slip class with `PayrollAfricaSalarySlip` (via `override_doctype_class` in `hooks.py`) so that method routes to the Payroll Africa engine:

```
Salary Slip (save/submit)
        ↓
payroll_africa.engine.salary_slip.apply_regional_deductions()
        ↓  resolves country (SSA → Employee → Company)
payroll_africa.engine.registry.get_calculator(country)
        ↓  loads <Country>PayrollSettings
payroll_africa.calculators.<country>.<Country>Calculator.compute(slip)
        ↓
deduction/employer-contribution rows written back to the slip
```

> **Note on `regional_overrides`:** the comment in `hooks.py` explains why the app overrides the Salary Slip class instead of using HRMS's `regional_overrides` hook: that hook never fires for companies whose country is not the system country.

Income tax is handled in one of two ways:

- **Calculator.** Most countries' calculators compute income tax themselves and return it as `PAYE`, `PIT`, `IRSA`, `ITS`, or a country-suffixed variant. `_set_component_amount` in `engine/salary_slip.py` sets the amount on the matching row.
- **HRMS Income Tax Slab.** For Zambia, Malawi, Tanzania, Rwanda, Burundi, Nigeria, Mozambique and Angola the calculator returns no income-tax amount. Income tax comes from a salary component with `variable_based_on_taxable_salary = 1` and the Income Tax Slab on the Salary Structure Assignment. Statutory contributions that are tax-deductible are created with `exempted_from_income_tax = 1`, so HRMS subtracts them from taxable income first.

> **Error handling:** if a calculator raises an exception, the engine logs it to **Error Log** (title `Payroll Africa: calculator failed for <country>`) and re-raises a `frappe.ValidationError` naming the country. The Salary Slip save will fail visibly — errors are never swallowed silently.

## Supported countries

The 54 countries come from `COUNTRY_MAP` in `payroll_africa/engine/registry.py`. **Components** lists the salary components each calculator returns (read from `calculators/<country>.py`). **Currency** is the currency of the country's `<Country> Payroll Template` Salary Structure; "—" means the app creates no template for that country.

### East Africa

| Country | Currency | Components |
|---------|----------|------------|
| [Kenya](countries/kenya.md) | KES | NSSF Employee, NSSF Employer, SHIF, Housing Levy, Employer Housing Levy, NITA, PAYE |
| [Uganda](countries/uganda.md) | UGX | PAYE UG, NSSF Employee UG, NSSF Employer UG, LST |
| [Tanzania](countries/tanzania.md) | TZS | NSSF Employee TZ, NSSF Employer TZ, SDL, WCF, PAYE TZ |
| [Rwanda](countries/rwanda.md) | RWF | Pension Employee/Employer RW, Maternity Employee/Employer RW, CBHI RW, Occupational Hazards RW, PAYE RW |
| [Burundi](countries/burundi.md) | BIF | INSS Employee/Employer BI, Health Insurance Employee/Employer BI, Training Fund Employee/Employer BI, Work Injury BI, PAYE BI |
| [Ethiopia](countries/ethiopia.md) | ETB | PIT, Pension Employee, Pension Employer |
| [Djibouti](countries/djibouti.md) | DJF | PIT, CNSS Employee, CNSS Employer |
| [Eritrea](countries/eritrea.md) | ERN | PIT, NICE Employee, NICE Employer |
| [Somalia](countries/somalia.md) | — | None (calculator returns nothing) |
| [South Sudan](countries/south-sudan.md) | — | None (calculator returns nothing) |
| [Sudan](countries/sudan.md) | SDG | PIT, NSIF Employee, NSIF Employer |

### Southern Africa

| Country | Currency | Components |
|---------|----------|------------|
| [Malawi](countries/malawi.md) | MWK | Pension Employee MW, Pension Employer MW (PAYE via slab) |
| [Zambia](countries/zambia.md) | ZMW | NAPSA Employee/Employer ZM, NHIMA Employee/Employer ZM (PAYE ZM via slab) |
| [Mozambique](countries/mozambique.md) | MZN | INSS Employee MZ, INSS Employer MZ (income tax via slab) |
| [Angola](countries/angola.md) | AOA | INSS Employee AO, INSS Employer AO (income tax via slab) |
| [Botswana](countries/botswana.md) | BWP | PAYE |
| [South Africa](countries/south-africa.md) | ZAR | PAYE, UIF Employee, UIF Employer, SDL |
| [Namibia](countries/namibia.md) | NAD | PAYE, Social Security Employee/Employer, VET Levy, Employees Compensation |
| [Madagascar](countries/madagascar.md) | MGA | IRSA, CNaPS Employee/Employer, Health Insurance Employee/Employer, FMFP Training Fund |
| [Zimbabwe](countries/zimbabwe.md) | — | PAYE, NSSA Pension Employee/Employer, AIDS Levy |
| [Lesotho](countries/lesotho.md) | LSL | PAYE |
| [Eswatini](countries/eswatini.md) | SZL | PAYE, ENPF Employee/Employer, Skills Development Levy |

### West Africa

| Country | Currency | Components |
|---------|----------|------------|
| [Nigeria](countries/nigeria.md) | NGN | Pension Employee/Employer NG, NHF NG, NHIS Employee/Employer NG, NSITF NG, ITF NG (PAYE via slab) |
| [Ghana](countries/ghana.md) | GHS | PAYE, SSNIT Employee, SSNIT Employer, Tier 2 Pension Employer |
| [Ivory Coast](countries/ivory-coast.md) | XOF | ITS, CNPS Retirement Employee/Employer, CNPS Family Allowances, Work Injury Insurance, Housing Construction Fund, Vocational Training Tax |
| [Senegal](countries/senegal.md) | XOF | Income Tax, IPRES Pension Employee/Employer, CSS Health Employee/Employer, AMO Health Employee/Employer |
| [Mali](countries/mali.md) | XOF | PIT, INSS Pension Employee/Employer, AMO Health Employee/Employer |
| [Niger](countries/niger.md) | XOF | PIT, CNSS Pension Employee/Employer, AMO Health Employee/Employer |
| [Burkina Faso](countries/burkina-faso.md) | XOF | PIT, CNSS Pension Employee/Employer, AMO Health Employee/Employer |
| [Benin](countries/benin.md) | XOF | PIT, CNSS Pension Employee/Employer, AMO Health Employee/Employer |
| [Togo](countries/togo.md) | XOF | PIT, CNSS Employee/Employer, INAM Employee/Employer |
| [Guinea](countries/guinea.md) | GNF | PIT, INSS Pension Employee/Employer, INSS Family Allowances, AMO Health Employee/Employer, Work Injury Insurance |
| [Sierra Leone](countries/sierra-leone.md) | SLE | PAYE, NASSIT Employee/Employer |
| [Liberia](countries/liberia.md) | LRD | PAYE, NASSCorp Employee/Employer |
| [Gambia](countries/gambia.md) | GMD | PIT, SSHFC Employee/Employer |
| [Guinea-Bissau](countries/guinea-bissau.md) | XOF | PIT, INSS Employee/Employer |
| [Cabo Verde](countries/cabo-verde.md) | CVE | PIT, INPS Employee/Employer, Work Injury Insurance |
| [Mauritania](countries/mauritania.md) | MRU | PIT, CNSS Employee/Employer, CNAM Health Employee/Employer |

### North Africa

| Country | Currency | Components |
|---------|----------|------------|
| [Egypt](countries/egypt.md) | EGP | Income Tax, Social Insurance Employee/Employer, Health Insurance Employee/Employer, Martyrs Fund |
| [Morocco](countries/morocco.md) | MAD | IR, CNSS Employee/Employer |
| [Tunisia](countries/tunisia.md) | TND | IRPP, CNSS Employee/Employer, Social Solidarity Contribution |
| [Algeria](countries/algeria.md) | DZD | PIT, CNAS Employee/Employer |
| [Libya](countries/libya.md) | LYD | PIT, SSF Employee/Employer, Jehad Tax, Solidarity Fund |

### Central Africa

| Country | Currency | Components |
|---------|----------|------------|
| [DR Congo](countries/drc.md) | CDF | INSS Pension Employee/Employer CD, INSS Family Benefits CD, INSS Occupational Risks CD, INPP CD, ONEM CD, PAYE CD |
| [Cameroon](countries/cameroon.md) | — | PIT, CNPS Pension Employee/Employer, CNPS Family Allowances, CFC Housing Employee/Employer, FNE Employment Fund, CRTV Royalty, Taxe Communale, Work Injury Insurance |
| [Gabon](countries/gabon.md) | — | PIT, CNSS Employee/Employer |
| [Congo](countries/congo.md) | — | PIT, CNSS Employee/Employer, CAMU Health Employer |
| [Central African Republic](countries/central-african-republic.md) | — | PIT, CNSS Employee/Employer |
| [Chad](countries/chad.md) | — | PIT, CNPS Pension Employee/Employer, CNPS Family Allowances, Work Injury Insurance |
| [Equatorial Guinea](countries/equatorial-guinea.md) | — | PIT, CNSS Employee/Employer, WPF Employee/Employer |
| [Sao Tome and Principe](countries/sao-tome-and-principe.md) | — | PIT, INSS Employee/Employer |
| [Comoros](countries/comoros.md) | KMF | PIT, CNSS Employee/Employer |

### Indian Ocean

| Country | Currency | Components |
|---------|----------|------------|
| [Mauritius](countries/mauritius.md) | MUR | PAYE, NSF Employee/Employer, CSG, CSG Employer, HRDC Levy, PRGF, Fair Share Contribution |
| [Seychelles](countries/seychelles.md) | SCR | PAYE, Social Security Employer |

> **Note:** the Zambia calculator returns no income tax. `setup.py` creates the `Zambia PAYE 2025` Income Tax Slab and the `PAYE ZM` component, and the patch `patches/fix_zambia_paye_annual_slab.py` corrects that slab on existing sites. The country pages give each country's exact rules.

## In this documentation

- [Getting Started](getting-started/README.md) — install, first run, settings, roles
- [Workflows](workflows/README.md) — step-by-step operating procedures
- [Reference](reference/README.md) — DocType field tables, custom fields, print format
- [Countries](countries/README.md) — per-country settings, rates, and reports
- [Reports](reports/README.md) — statutory return and remittance reports
- [Administration](administration/README.md) — scheduled jobs, API, troubleshooting
- [Developer](developer/README.md) — architecture, hooks, extending
