---
title: Employer Contributions on the Salary Slip
order: 70
---

Many African countries require the employer to contribute to statutory funds in addition to the employee's deductions (for example NSSF Employer and NITA in Kenya, UIF Employer and SDL in South Africa, SSNIT Employer in Ghana). Payroll Africa keeps these employer-only amounts on the slip without reducing the employee's net pay.

## How employer contributions are stored

The engine's `_set_component_amount()` function checks whether the Salary Slip DocType has a dedicated `employer_contributions` child table field (fieldname `employer_contributions`, options `Salary Detail`):

```python
def _get_employer_contributions_field():
    meta = frappe.get_meta("Salary Slip")
    for field in meta.get_table_fields():
        if field.fieldname == "employer_contributions":
            return "employer_contributions"
    # fallback: any table field with "employer" or "contribution" in the name
    ...
    return None
```

### If the `employer_contributions` table exists

Employer-only components are appended to that child table. They remain entirely separate from employee deductions and do not appear in the **Deductions** section of the slip or in net pay calculation.

### If the table does not exist (this site: HRMS v16 Salary Slip has none)

Employer-only components fall back to the `deductions` table with two flags set:

| Flag | Value | Effect |
|------|-------|--------|
| `statistical_component` | 1 | Row is shown on the slip but HRMS leaves it out of Total Deduction |
| `do_not_include_in_total` | 1 | Amount is not subtracted from gross pay when computing net pay |

This is what you see on a Kenya slip:

![Kenya salary slip deductions showing statistical employer rows](../images/kenya-salary-slip-02-deductions.png)

In the example above (gross KES 150,000):
- **Employee deductions** (reduce net pay): PAYE 46,369.70, NSSF Employee 2,160.00, SHIF 4,125.00, Housing Levy 2,250.00
- **Employer-only rows** (statistical, do not reduce net pay): NSSF Employer 2,160.00, Employer Housing Levy 2,250.00, NITA 50.00

The **Total Deduction** shown on the slip is 54,904.70, which is exactly the four employee rows: 46,369.70 + 2,160.00 + 4,125.00 + 2,250.00 = 54,904.70. The three statistical employer rows (4,460.00 together) are not in it. Net Pay = 150,000.00 − 54,904.70 = 95,095.30, as shown on the slip.

> **Note:** The [Salary Slip Africa Standard](../reference/salary-slip-africa-standard.md) print format lists every deduction row with an amount, including the statistical employer rows, but prints `doc.total_deduction` as the total. On paper the listed rows therefore add up to more than the printed Total Deductions.

## Salary Component type: Employer Contribution

The app adds a third option `Employer Contribution` to `Salary Component.type` (via a property setter). Employer-only components are created with this type:

| Component | Type | `is_employer_only` flag set by calculator |
|-----------|------|------------------------------------------|
| NSSF Employer | Employer Contribution | True |
| Employer Housing Levy | Employer Contribution | True |
| NITA | Employer Contribution | True |
| NSSF Employee | Deduction | False |
| SHIF | Deduction | False |
| Housing Levy | Deduction | False |

## Reading employer contribution amounts in reports

The **Employer Contributions** report (`/desk/query-report/Employer Contributions`) reads rows from the Salary Slip `deductions` table where `statistical_component = 1`. The **Cost to Company** report combines earnings with the employer contributions.

## Salary Structure template and employer contributions

The `Kenya Payroll Template` Salary Structure is created at install time. You do not need to put `NSSF Employer`, `Employer Housing Levy` or `NITA` into a structure: if a row is missing on the slip, `_set_component_amount()` appends it with the statistical flags, provided the Salary Component exists (otherwise it writes an Error Log titled "Payroll Africa: Missing Salary Component").

`_create_salary_structure()` puts components of type **Employer Contribution** into the structure's `employer_contributions` table when Salary Structure has one, and leaves them out otherwise. On the sandbox the Kenya template has all seven components (PAYE, NSSF Employee, NSSF Employer, SHIF, Housing Levy, Employer Housing Levy, NITA) in its **Deductions** table and an empty `employer_contributions` table.

> **Unverified:** why the sandbox template holds the employer components in Deductions although Salary Structure has an `employer_contributions` table. A likely cause is that the template was created before those components had type Employer Contribution; the code path that produced it was not reproduced.
