---
title: Salary Slip Custom Fields
order: 20
---

Payroll Africa adds custom fields to several stock HRMS/ERPNext DocTypes. All fields are created or updated by `_setup_custom_fields()` in `setup.py`, called during `after_install` and `after_migrate`. They are removed by `before_uninstall`.

## Employee

Fields added to the **Employee** DocType.

### Payroll Country

| Property | Value |
|----------|-------|
| Fieldname | `payroll_country` |
| Label | Payroll Country |
| Type | Link → Country |
| Insert after | `company` |
| Required | No |
| Description | "Country for statutory payroll deduction rules. Falls back to Company country if not set." |

This is the primary input for the [country resolution](../getting-started/country-resolution.md) algorithm. It appears in the **Company Details** section of the Employee form, immediately after the **Company** field.

![Employee form showing Payroll Country set to Kenya](../images/employee-payroll-country-01-field.png)

Leave blank when the employee's statutory country matches the Company country. Set explicitly for expatriates or employees with cross-border obligations.

### Zambia Statutory IDs (collapsible section)

These three fields appear in a collapsible **Zambia Statutory IDs** section (fieldname `zm_statutory_section`, `collapsible = 1`) inserted after `payroll_country`. They are needed for Zambia statutory return reports.

| Fieldname | Label | Type | Description |
|-----------|-------|------|-------------|
| `zm_tpin` | ZRA TPIN | Data | Zambia Revenue Authority Taxpayer Identification Number |
| `zm_nrc` | NRC Number | Data | National Registration Card number |
| `zm_napsa_no` | NAPSA Number | Data | National Pension Scheme Authority member number |
| `zm_nhima_no` | NHIMA Number | Data | National Health Insurance Management Authority number |

These fields are visible for all employees but are only relevant for employees in Zambia.

### Kenya Statutory IDs (collapsible section)

These four fields appear in a collapsible **Kenya Statutory IDs** section (fieldname
`ke_statutory_section`, `collapsible = 1`) inserted after `zm_nhima_no`. They are read by the
NSSF, SHIF, and P10 Kenya statutory reports.

| Fieldname | Label | Type | Description |
|-----------|-------|------|-------------|
| `tax_id` | KRA PIN / Tax ID | Data | Kenya Revenue Authority Personal Identification Number |
| `national_id` | National ID | Data | Kenya National ID (Huduma Namba). Used in NSSF and SHIF report columns. |
| `ke_cb` | *(Column Break)* | Column Break | Layout break — splits the section into two columns. |
| `nssf_no` | NSSF Number | Data | National Social Security Fund member number. Used in the NSSF Remittance report. |

These fields are visible for all employees but are only relevant for employees in Kenya. The
`national_id` and `nssf_no` fields are queried by the NSSF and SHIF report SQL (`e.nssf_no`,
`e.national_id`); populate them on each Employee record to see values in those reports.

## Salary Structure Assignment

Fields added to the **Salary Structure Assignment** DocType.

### Payroll Country

| Property | Value |
|----------|-------|
| Fieldname | `payroll_country` |
| Label | Payroll Country |
| Type | Link → Country |
| Insert after | `employee` |
| Required | No |
| Description | "Date-effective payroll country for this assignment. Overrides Employee and Company country." |

This is the highest-priority source in the [country resolution](../getting-started/country-resolution.md) chain. Set it on a Salary Structure Assignment only when you need a date-bounded override — for example, an employee who is temporarily seconded to a different country for one pay period. Leave blank in the normal case.

### Payroll Africa Notes

| Property | Value |
|----------|-------|
| Fieldname | `payroll_africa_notes` | 
| Label | Payroll Africa Notes |
| Type | Small Text |
| Insert after | `payroll_africa_section` (section "Payroll Africa", after `payroll_cost_centers`) |

Free-text notes field for payroll-country-related annotations on the assignment (e.g. "On secondment to Uganda 2026-Q1").

## Salary Component

Fields added to the **Salary Component** DocType.

### Kenya P9A and P10A tax card type tags

These two fields are used by the Kenya statutory reports (**P9A Tax Deduction Card** and **P10 Monthly Tax Return**) to classify each component into the correct column of the statutory form.

| Fieldname | Label | Type | Options |
|-----------|-------|------|---------|
| `p9a_tax_deduction_card_type` | P9A Tax Deduction Card Type | Select | Basic Salary, Benefits NonCash, Value of Quarters, Total Gross Pay, E1/E2/E3 Defined Contribution Retirement Scheme, Owner Occupied Interest, Retirement Contribution and Owner Occupied Interest, Chargeable Pay, Housing Levy, SHIF, Tax Charged, Personal Relief, Insurance Relief, PAYE Tax |
| `p10a_tax_deduction_card_type` | P10A Tax Deduction Card Type | Select | Basic Salary, Housing Allowance, Transport Allowance, Leave Pay, Overtime, Directors Fee, Other Allowance, Total Cash Pay, Value of Car Benefit, Other Non Cash Benefits, Total Non Cash Pay, Global Income, Type of Housing, Rent of House, Computed Rent of House, Rent Recovered from Employee, Net Value of Housing, Total Gross Pay, 30 Percent of Cash Pay, Actual Contribution, Permissible Limit, Mortgage Interest, Affordable Housing Levy, SHIF, Amount of Benefit, Taxable Pay, Tax Payable, Monthly Personal Relief, Amount of Insurance, PAYE Tax, Self Assessed PAYE Tax |

Both fields appear in a collapsible section **Kenya Statutory Tags** (fieldname `payroll_africa_section`, inserted after `description`). They are only meaningful for Kenya salary components.

## Salary Component type extension

The `type` field on **Salary Component** is extended by a property setter to add a third option:

| Previous options | Added option |
|-----------------|--------------|
| Earning, Deduction | **Employer Contribution** |

Employer-only components (e.g. `NSSF Employer`, `Employer Housing Levy`, `NITA`) are created with `type = "Employer Contribution"`. This distinguishes them from employee deductions in the component list and in salary structures. See [Employer Contributions](../workflows/employer-contributions.md).
