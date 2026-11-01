---
title: NAPSA Remittance
order: 750
---

The **NAPSA Remittance** report lists every submitted employee salary slip for the selected Zambia company and period, together with the employee and employer National Pension Scheme Authority (NAPSA) contribution amounts. Use it to prepare the monthly remittance schedule that is submitted to NAPSA together with the payment.

## Who uses it

- HR Managers and HR Users preparing the monthly NAPSA payment schedule for the Zambia Revenues Authority.
- Payroll accountants reconciling pension deductions against the bank transfer.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Zambia company only. The filter's `get_query` restricts the lookup to companies whose `country = "Zambia"`. On load the report keeps your default company when it is a Zambia company; otherwise it selects the first Zambia company. |
| **From Date** | Date | ✓ | Start of the pay period (`ss.start_date >=`). |
| **To Date** | Date | ✓ | End of the pay period (`ss.end_date <=`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name from the Salary Slip. |
| **NAPSA No** | `zm_napsa_no` | Data | Employee custom field `zm_napsa_no` (NAPSA member number). Null until populated on the Employee record. |
| **NRC** | `zm_nrc` | Data | Employee custom field `zm_nrc` (National Registration Card number). |
| **Gross Pay** | `gross_pay` | Currency | `ss.gross_pay` — total gross earnings on the submitted slip. |
| **Employee (5%)** | `napsa_employee` | Currency | Amount of the `NAPSA Employee ZM` salary component deducted from the employee. |
| **Employer (5%)** | `napsa_employer` | Currency | Amount of the `NAPSA Employer ZM` salary component charged to the employer. |
| **Total NAPSA** | `total_napsa` | Currency | Sum of employee and employer contributions (`napsa_employee + napsa_employer`). |

A totals row is appended (`add_total_row: 1`).

## How numbers are calculated

The report queries `tabSalary Slip` joined to `tabEmployee` for all submitted slips (`docstatus = 1`) matching the company and date range. Component amounts are fetched in a single batch query on `tabSalary Detail` using `fetch_component_amounts` (see `report/utils.py`):

```
napsa_employee = amount WHERE salary_component = 'NAPSA Employee ZM'
                         AND parentfield IN ('deductions', 'employer_contributions')
napsa_employer = amount WHERE salary_component = 'NAPSA Employer ZM'
total_napsa    = napsa_employee + napsa_employer
```

The calculator (`calculators/zambia.py`) applies a **5 % rate on gross pay** for each side, subject to the monthly ceiling defined in **Zambia Payroll Settings** (`napsa_ceiling`). Once gross pay exceeds the ceiling, both contributions are capped at `ceiling × 0.05`. On the sample site (March 2026, 6 employees), contributions for the lowest-paid employee (gross ZMW 20,000) are ZMW 427.05 each side — this equals the ceiling contribution (the ZMW 8,541 statutory ceiling × 5 % = ZMW 427.05), confirming that all five lower-paid employees hit the ceiling.

**Sample data (March 2026, sample company for Zambia):**

| Employee | Gross Pay | Employee 5 % | Employer 5 % | Total |
|---|---|---|---|---|
| HR-EMP-00031 | ZMW 25,000 | 427.05 | 427.05 | 854.10 |
| HR-EMP-00032 | ZMW 20,000 | 427.05 | 427.05 | 854.10 |

> **Note:** `zm_napsa_no` and `zm_nrc` are null in the sample dataset; populate these on the Employee record before submitting to NAPSA.

## Screenshot

![NAPSA Remittance report for the sample Zambia company, March 2026](../images/napsa-remittance-01-report.png)

*NAPSA Remittance showing five employees for March 2026. NAPSA No and NRC columns are blank in the sandbox dataset; populate them on each Employee record before submitting to NAPSA.*

## Export and scheduling

Use **Actions → Export** (top-right of the report) to download to Excel or CSV. For automated monthly delivery, create an **Auto Email Report** record pointing at this report with the Zambia company filters.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Zambia](../countries/zambia.md) — statutory rates and NAPSA ceiling
- [NHIMA Remittance](nhima-remittance.md) — health insurance remittance (same company, same period)
- [ZRA P11 PAYE Return](zra-p11-paye-return.md) — PAYE return for Zambia
