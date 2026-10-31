---
title: Statutory Deductions Summary
order: 1010
---

The **Statutory Deductions Summary** report shows all statutory deductions from submitted salary slips for the selected company and period. Unlike country-specific reports, it dynamically generates one column for every distinct non-statistical deduction component found in the data — making it useful for any country and for quick multi-deduction reconciliation.

## Who uses it

- HR Managers and HR Users checking total deductions across all statutory lines for a company and month.
- Finance managers reconciling payroll journals: the report columns match the salary component names used as ledger accounts.
- Auditors comparing gross-to-net figures across multiple employees.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Any company with submitted salary slips. |
| **From Date** | Date | ✓ | Start of pay period (`ss.start_date >=`). |
| **To Date** | Date | ✓ | End of pay period (`ss.end_date <=`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings. |
| *(one column per component)* | `<component_lower>` | Currency | Amount of each distinct deduction component found in the data for the period. Column names are derived from the component name: lowercase, spaces replaced with underscores (e.g. `PAYE` → `paye`, `Housing Levy` → `housing_levy`). Statistical components (`statistical_component = 1`) are excluded. |
| **Net Pay** | `net_pay` | Currency | Net pay from the salary slip. |

A totals row is appended.

## How numbers are calculated

The report queries `tabSalary Slip` for submitted slips matching company and date range, then fetches all `tabSalary Detail` rows where `parentfield = 'deductions'` and `statistical_component` is false or null. It pivots these into a single row per employee:

```python
# salary_component names become dynamic column fieldnames
for detail in slip_details[slip_name]:
    fieldname = detail.salary_component.lower().replace(" ", "_")
    slip[fieldname] = flt(detail.amount)
```

Columns are sorted alphabetically by component name. The same component may appear across employees with different amounts. If a component appears only for some employees, the others show 0.

**Sample data (February 2026, sample company for Kenya — 6 employees shown):**

| Employee | Gross (KES) | PAYE | SHIF | Housing Levy | NSSF Employee | Net Pay |
|---|---|---|---|---|---|---|
| HR-EMP-00001 | 150,000 | 46,369.70 | 4,125.00 | 2,250.00 | 2,160.00 | 95,095.30 |
| HR-EMP-00002 | 120,000 | 36,315.95 | 3,300.00 | 1,800.00 | 2,160.00 | 76,424.05 |

## Screenshot

![Statutory Deductions Summary report showing Kenya employees for February 2026](../images/statutory-deductions-summary-01-report.png)

The report above shows the sample company for Kenya (February 2026), with columns for PAYE, SHIF, Housing Levy, and NSSF Employee dynamically generated from the submitted slips' deduction lines.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV. For monthly automated delivery, configure an **Auto Email Report** with the company and date range filters.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- Country-specific reports (PAYE, social security) for break-out schedules: see each country page.
- [Rate Change Audit Trail](rate-change-audit-trail.md) — audit history for settings changes
