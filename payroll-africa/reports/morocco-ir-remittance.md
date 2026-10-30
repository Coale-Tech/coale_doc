---
title: Morocco IR Remittance
order: 320
---

The **Morocco IR Remittance** report shows Impôt sur le Revenu (IR) income tax amounts per employee per month in a transactional format. Each row represents one month's IR deduction for one employee, with the month derived from the slip's end date. Used to prepare the monthly IR return for the Direction Générale des Impôts.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/morocco_ir_remittance/`. Also in the legacy directory; module-level copy is registered. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined. Uses its own `get_conditions` function.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Morocco company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Component | `component` | Data | Always `IR` (the IR salary component name). |
| Amount | `amount` | Currency | IR income tax in MAD. |
| Month | `month` | Data | `YYYY-MM` derived from `DATE_FORMAT(ss.end_date, '%%Y-%%m')`. |

## How numbers are calculated

Uses a direct JOIN:

```sql
SELECT ss.employee, ss.employee_name,
       sd.salary_component AS component,
       sd.amount,
       DATE_FORMAT(ss.end_date, '%Y-%m') AS month
FROM `tabSalary Slip` ss
INNER JOIN `tabSalary Detail` sd ON sd.parent = ss.name
WHERE ss.docstatus = 1
  AND sd.parentfield = 'deductions'
  AND sd.salary_component = 'IR'
```

One row per employee per month. Ordered by `ss.end_date, ss.employee`.

## Screenshot

![Morocco IR Remittance report](../images/morocco-ir-remittance-01-report.png)

> No Morocco employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. File monthly with the DGI.

## Country page

See [Morocco](../countries/morocco.md) for IR tax bands, allowances, and statutory references.
