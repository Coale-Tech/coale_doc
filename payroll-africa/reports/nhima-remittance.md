---
title: NHIMA Remittance
order: 770
---

The **NHIMA Remittance** report lists each employee's National Health Insurance Management Authority (NHIMA) contributions for the selected Zambia company and period. It supports the monthly remittance schedule submitted to NHIMA.

## Who uses it

- HR Managers and HR Users preparing the NHIMA payment schedule for Zambia.
- Payroll accountants reconciling health insurance deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Zambia company only (`get_query` filters by `country = "Zambia"`). On load the report keeps your default company when it is a Zambia company; otherwise it selects the first Zambia company. |
| **From Date** | Date | ✓ | Start of the pay period (`ss.start_date >=`). |
| **To Date** | Date | ✓ | End of the pay period (`ss.end_date <=`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name from the Salary Slip. |
| **NHIMA No** | `zm_nhima_no` | Data | Employee custom field `zm_nhima_no` (NHIMA membership number). |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings on the submitted slip. |
| **Employee (1%)** | `nhima_employee` | Currency | Amount of the `NHIMA Employee ZM` salary component. |
| **Employer (1%)** | `nhima_employer` | Currency | Amount of the `NHIMA Employer ZM` salary component. |
| **Total NHIMA** | `total_nhima` | Currency | `nhima_employee + nhima_employer`. |

A totals row is appended.

## How numbers are calculated

The report fetches submitted salary slips matching company and date range, then batch-queries `tabSalary Detail` for components `NHIMA Employee ZM` and `NHIMA Employer ZM`:

```
nhima_employee = amount WHERE salary_component = 'NHIMA Employee ZM'
nhima_employer = amount WHERE salary_component = 'NHIMA Employer ZM'
total_nhima    = nhima_employee + nhima_employer
```

The Zambia calculator applies **1 % of gross pay** to each side (employee and employer), with no ceiling defined by default in **Zambia Payroll Settings**. On the sample data (March 2026):

| Employee Name | Gross Pay | Employee 1 % | Employer 1 % | Total |
|---|---|---|---|---|
| Bwalya Mulenga | ZMW 25,000 | 250.00 | 250.00 | 500.00 |
| Chanda Phiri | ZMW 20,000 | 200.00 | 200.00 | 400.00 |
| Mwamba Kapasa | ZMW 14,000 | 140.00 | 140.00 | 280.00 |
| Mutinta Banda | ZMW 10,000 | 100.00 | 100.00 | 200.00 |
| Chilufya Tembo | ZMW 8,000 | 80.00 | 80.00 | 160.00 |
| **Total** | **ZMW 77,000** | **770.00** | **770.00** | **1,540.00** |

## Screenshot

![NHIMA Remittance showing five CoaleTech Zambia employees for March 2026 — NHIMA Employee and Employer each 1 % of gross](../images/nhima-remittance-01-report.png)

CoaleTech Zambia, March 2026. Five employees, gross ZMW 8,000–25,000. NHIMA No is blank; populate `zm_nhima_no` on each Employee record before submitting to NHIMA. Both employee and employer contribute 1 % of gross (no ceiling configured by default).


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV. Configure an **Auto Email Report** for automated monthly delivery.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Zambia](../countries/zambia.md) — statutory rates
- [NAPSA Remittance](napsa-remittance.md) — pension remittance (same company, same period)
- [ZRA P11 PAYE Return](zra-p11-paye-return.md) — PAYE return
