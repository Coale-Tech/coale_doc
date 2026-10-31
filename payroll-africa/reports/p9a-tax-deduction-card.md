---
title: P9A Tax Deduction Card
order: 870
---

The **P9A Tax Deduction Card** report produces the KRA P9A annual tax deduction card for a single Kenya employee for the selected fiscal year. The P9A is the official KRA document showing month-by-month earnings and tax deducted, required when an employee files their annual returns or changes employer.

## Who uses it

- HR Managers and HR Users generating the statutory P9A card for each Kenya employee.
- Employees who need the P9A card for their annual KRA income tax return.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Kenya company only (`get_query` restricts to `country = "Kenya"`). |
| **Employee** | Link → Employee | ✓ | The employee for whom the card is generated (filtered by company). |
| **Fiscal Year** | Link → Fiscal Year | ✓ | The fiscal year to cover. Defaults to the current fiscal year. |

## Columns

One row per calendar month within the fiscal year (months outside the fiscal year are skipped):

| Column | Label | Type | Description |
|---|---|---|---|
| **Month** | Month | Data | Month name (January … December). |
| **Basic Salary \| A** | basic_salary | Currency | Basic salary component. |
| **Benefits NonCash \| B** | benefits_non_cash | Currency | Non-cash benefits (value of car, etc.). |
| **Value of Quarters \| C** | value_of_quarters | Currency | Value of quarters/housing benefit. |
| **Total Gross Pay \| D** | total_gross_pay | Currency | Sum of all earnings for the month. |
| **E1 (30% of A)** | e1_defined_contribution | Currency | Lesser of 30 % of basic or actual pension contribution (defined contribution limit). |
| **E2 (NSSF)** | e2_defined_contribution | Currency | NSSF employee contribution. |
| **E3 (Other)** | e3_defined_contribution | Currency | Other allowable pension contributions. |
| **Owner Occupied Interest \| F** | owner_occupied_interest | Currency | Owner-occupied mortgage interest relief. |
| **Retirement + Owner \| G** | retirement_and_owner_interest | Currency | `E1 + E2 + E3 + F`. |
| **Chargeable Pay \| H** | chargeable_pay | Currency | `D − G`. |
| **Tax Charged \| I** | tax_charged | Currency | Gross PAYE on chargeable pay before reliefs. |
| **Personal Relief \| K** | personal_relief | Currency | Monthly personal relief (KES 2,400/month as at 2025). |
| **Insurance Relief** | insurance_relief | Currency | SHIF/life insurance relief. |
| **PAYE Tax \| L** | paye_tax | Currency | `I − K − Insurance Relief`. |
| **Housing Levy \| N** | housing_levy | Currency | Affordable Housing Levy (1.5 % of gross). |
| **SHIF \| J** | shif | Currency | Social Health Insurance Fund deduction. |

## How numbers are calculated

The report loops through each month of the fiscal year, retrieves the submitted salary slip for that employee and month, and reads salary components by their `p10a_tax_deduction_card_type` tag or direct component name mapping. If no slip exists for a month, the month row is omitted.

**Sample data (Fiscal Year 2026, sample company for Kenya — one employee):**

| Month | Gross (KES) | Chargeable Pay | Tax Charged | PAYE Tax | SHIF | Housing Levy |
|---|---|---|---|---|---|---|
| January | 150,000 | 145,640 | 48,769.70 | 46,369.70 | 4,125.00 | 2,250.00 |
| February | 150,000 | 145,640 | 48,769.70 | 46,369.70 | 4,125.00 | 2,250.00 |

## Screenshot

![P9A Tax Deduction Card with company auto-filled but no employee selected](../images/p9a-tax-deduction-card-01-report.png)

On page load the Kenya company filter is auto-populated. The report waits for both **Employee** and **Fiscal Year** to be selected before returning data — without an employee selected the result set is empty.

## Export and scheduling

Use **Actions → Export** to download to Excel or print as a PDF for the employee.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Kenya](../countries/kenya.md) — PAYE bands, reliefs
- [P10 Monthly Tax Return](p10-monthly-tax-return.md) — monthly P10A return
- [SHIF Remittance](shif-remittance.md) — health insurance
