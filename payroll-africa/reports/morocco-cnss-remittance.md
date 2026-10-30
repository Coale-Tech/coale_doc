---
title: Morocco CNSS Remittance
order: 310
---

The **Morocco CNSS Remittance** report shows CNSS (Caisse Nationale de Sécurité Sociale) contribution amounts per employee per component per month in a transactional format. Unlike other country reports, each row represents one salary component line (employee or employer share) rather than aggregating both on one row. This format simplifies import into the CNSS online portal (Damancom).

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/morocco_cnss_remittance/`. Also present in the legacy directory; module-level copy is registered. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined. This report uses its own `get_conditions` function (not `standard_slip_conditions`) but supports the same three filters.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Morocco company. Appends `AND ss.company = %(company)s`. |
| From Date | `from_date` | Date | No | Earliest slip start date (`ss.start_date >= %(from_date)s`). |
| To Date | `to_date` | Date | No | Latest slip end date (`ss.end_date <= %(to_date)s`). |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Component | `component` | Data | Salary component name (`CNSS Employee` or `CNSS Employer`). |
| Amount | `amount` | Currency | Contribution amount in MAD. |
| Month | `month` | Data | Month in `YYYY-MM` format derived from `ss.end_date` via `DATE_FORMAT(ss.end_date, '%%Y-%%m')`. |

## How numbers are calculated

Unlike other reports, Morocco CNSS uses a direct JOIN query on `tabSalary Detail`:

```sql
SELECT ss.employee, ss.employee_name,
       sd.salary_component AS component,
       sd.amount,
       DATE_FORMAT(ss.end_date, '%Y-%m') AS month
FROM `tabSalary Slip` ss
INNER JOIN `tabSalary Detail` sd ON sd.parent = ss.name
WHERE ss.docstatus = 1
  AND sd.parentfield = 'deductions'
  AND sd.salary_component IN ('CNSS Employee', 'CNSS Employer')
```

Rows are ordered by `ss.end_date, ss.employee, sd.salary_component`. Each employee produces two rows per month (one for each component), sorted alphabetically so `CNSS Employee` appears before `CNSS Employer`.

## Screenshot

![Morocco CNSS Remittance report](../images/morocco-cnss-remittance-01-report.png)

> No Morocco employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. The month column can be used to group by pay period when importing into Damancom.

## Country page

See [Morocco](../countries/morocco.md) for CNSS contribution rates, income ceiling, and statutory references.
