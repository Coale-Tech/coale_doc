---
title: Botswana BPF Remittance
order: 70
---

> **Not registered:** This report's source files exist in `payroll_africa/payroll_africa/report/botswana_bpf_remittance/` (the outer app directory) but the file is **not present** in the Frappe module at `payroll_africa/payroll_africa/payroll_africa/report/`. As a result the report is **not loaded** on the site, does not appear in the Desk, and cannot be run. See the [Reports index](README.md) for context.

The **Botswana BPF Remittance** report is intended to list monthly Botswana Public Officers Pension Fund (BPF) contributions per employee — both the employee share and the employer share — for remittance to the BPOPF (Botswana Public Officers Pension Fund) or a private employer-sponsored fund. Botswana has no mandatory national social security scheme; the BPF represents an optional or contractual occupational pension arrangement.

## Intended filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Botswana entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Intended columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Month | `month` | Data | `MMM-YYYY` formatted from `ss.start_date`. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| BPF Employee | `bpf_employee` | Currency | Salary component `BPF Employee`. |
| BPF Employer | `bpf_employer` | Currency | Salary component `BPF Employer` (statistical). |

Source: `payroll_africa/payroll_africa/report/botswana_bpf_remittance/botswana_bpf_remittance.py`.

## Calculation

```
BPF Employee = fixed monthly contribution or % of gross  (configured in Botswana Payroll Settings)
BPF Employer = fixed monthly contribution or % of gross
```

> **Unverified:** BPF contribution rates vary by fund. The calculator source code references `BPF Employee` and `BPF Employer` as salary components but does not define rates; amounts depend on the salary structure configured for the employee.

## Permissions (intended)

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Botswana country page](../countries/botswana.md)
- [Botswana PAYE Return](botswana-paye-return.md)
