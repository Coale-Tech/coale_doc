---
title: INSS Mozambique Remittance
order: 510
---

The **INSS Mozambique Remittance** report lists each employee's Instituto Nacional de Seguridade Social (INSS) contributions for the selected period in Mozambique. It shows employee share (3%), employer share (4%), and combined total (7%). Used to prepare the monthly INSS bulletin de cotisation.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/inss_mozambique_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`inss_mozambique_remittance.js`) defines three required filters and fills **Company** with your default company when it is a Mozambican company, otherwise with the first Mozambican company.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Mozambique company only (`country = "Mozambique"`). Auto-filled on load. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| INSS No | `mz_inss_no` | Data | Mozambique INSS number from `tabEmployee.mz_inss_no` (custom field). |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| Employee (3%) | `inss_employee` | Currency | Employee INSS at 3% of gross pay (`INSS Employee MZ`). |
| Employer (4%) | `inss_employer` | Currency | Employer INSS at 4% of gross pay (`INSS Employer MZ`). |
| Total (7%) | `total_inss` | Currency | `inss_employee + inss_employer`, computed in Python. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) joined with `tabEmployee` (for `mz_inss_no`), then calls `fetch_component_amounts()` for:

```
INSS Employee MZ → inss_employee  (3% employee contribution)
INSS Employer MZ → inss_employer  (4% employer contribution)
```

`total_inss = inss_employee + inss_employer` per row.

## Screenshot

![INSS Mozambique Remittance report showing 5 employees for March 2026](../images/inss-mozambique-remittance-01-report.png)

The sample company for Mozambique has 5 submitted slips for March 2026. **INSS No** is blank because `mz_inss_no` was not populated in the demo data.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Mozambique](../countries/mozambique.md) for INSS rates, income ceiling, and statutory references.
