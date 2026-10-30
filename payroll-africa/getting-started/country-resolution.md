---
title: Country Resolution
order: 40
---

Before computing deductions, the engine must determine which country's rules apply to a given employee. It checks three sources in priority order, stopping as soon as a non-empty value is found. This is implemented in `payroll_africa/engine/hooks.py: get_employee_country()`.

## Resolution order

```
1. Salary Structure Assignment.payroll_country  (date-effective override)
        ↓  if empty
2. Employee.payroll_country
        ↓  if empty
3. Company.country
```

### 1. Salary Structure Assignment — `payroll_country`

The highest-priority source. This field lets you assign an employee to a **different country's rules** for a specific period without changing the Employee record. A useful case: an expatriate temporarily on a secondment, whose statutory obligations differ from their home country.

The `get_effective_ssa_values()` helper reads the active Salary Structure Assignment for the combination of `(employee, company, salary_structure, on_date)` and returns `payroll_country` if set.

If no matching SSA has `payroll_country` set, the engine moves to step 2.

### 2. Employee — `payroll_country`

A `Link → Country` custom field added by the app (fieldname `payroll_country`, inserted after `company` in the Employee form). It appears in the **Company Details** section.

![Employee form showing the Payroll Country field set to Kenya](../images/employee-payroll-country-01-field.png)

The field description reads: *"Country for statutory payroll deduction rules. Falls back to Company country if not set."*

Set this field when the employee's statutory obligations differ from the company's domicile country (for example, a Kenyan national working for a Tanzania-registered entity but remaining subject to Kenyan PAYE).

If `Employee.payroll_country` is empty, the engine moves to step 3.

### 3. Company — `country`

The company's registered country (`Company.country`), which is set when the company is created. This is the fallback for the majority of employees whose country matches the company.

If none of the three sources yields a country, the engine returns `None` and `apply_regional_deductions` exits without modifying the slip.

## Practical examples

| Employee country | SSA country | Company country | Resolved country |
|------------------|-------------|-----------------|-----------------|
| *(empty)* | *(empty)* | Kenya | Kenya |
| Kenya | *(empty)* | Tanzania | Kenya |
| *(empty)* | Uganda | Kenya | Uganda |
| Zambia | Nigeria | Kenya | Nigeria |

The last row (SSA wins over Employee which wins over Company) confirms the strict priority ordering.

## Setting the Salary Structure Assignment override

1. Create a new Salary Structure Assignment (or open a draft one). Once an assignment is submitted the field can no longer be changed, and Desk hides it on submitted assignments where it is empty.
2. The **Payroll Country** field (fieldname `payroll_country`, Link to Country) sits directly below **Employee**. Its description reads: *"Date-effective payroll country for this assignment. Overrides Employee and Company country."*
3. Select the target country.
4. Fill the rest of the assignment (Salary Structure, From Date, Base, Income Tax Slab) and submit it.

![New Salary Structure Assignment with Payroll Country set to Uganda for a Kenya employee](../images/country-resolution-01-ssa-payroll-country.png)

In the example above, an employee of the sample company for Kenya is given Uganda as payroll country (the form was not saved). The engine looks up the assignment that is effective on the slip's **Start Date**, so slips for periods covered by this assignment use the Uganda calculator. Slips already saved are not changed until they are saved again or [recalculated](../workflows/recalculating-salary-slips.md).

## Related pages

- [Adding an Employee to a Country's Payroll](../workflows/adding-employee-to-payroll.md)
- [Recalculating Draft Salary Slips](../workflows/recalculating-salary-slips.md)
