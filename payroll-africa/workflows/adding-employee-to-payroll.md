---
title: Adding a New Employee to a Country's Payroll
order: 60
---

When you onboard a new employee, two records must be set up before the first payroll run: the Employee record (with `payroll_country`) and a Salary Structure Assignment. Countries whose PAYE comes from an HRMS Income Tax Slab (Zambia, Malawi, Tanzania, Rwanda, Burundi, Nigeria, Mozambique, Angola) also need the correct slab linked on the assignment.

## Step 1: Create the Employee

1. Go to **HR → Employee → New**.
2. Fill in the standard employee fields (name, date of joining, company, etc.).
3. In the **Company Details** section, set **Payroll Country** (`payroll_country`) to the country whose statutory rules apply to this employee.
   - If the employee's obligations match the Company's country, leave this blank — the engine will fall back to `Company.country`.
   - If the employee is an expatriate or is subject to a different country's rules, set it explicitly.
4. For Zambia employees, also fill in:
   - **ZRA TPIN** (`zm_tpin`) — taxpayer identification number
   - **NRC Number** (`zm_nrc`) — national registration card
   - **NAPSA Number** (`zm_napsa_no`) — pension fund member number
   - **NHIMA Number** (`zm_nhima_no`) — health insurance number
5. Save the Employee.

![Employee form showing Payroll Country set to Kenya](../images/employee-payroll-country-01-field.png)

## Step 2: Create a Salary Structure Assignment

1. Open the **Salary Structure Assignment** list (`/desk/salary-structure-assignment`) and click **Add Salary Structure Assignment**.
2. Set the required fields:

| Field | Description |
|-------|-------------|
| **Employee** | The new employee |
| **Salary Structure** | A **submitted**, active structure of the employee's company. The `<Country> Payroll Template` structures are drafts on the default company, so copy one to your company, add earnings and submit it first (see [Salary Components and Structures](../reference/salary-components-and-structures.md)). On the sample site Kenya employees use `Demo Payroll - Kenya`. |
| **From Date** | Effective date of this assignment — usually the date of joining |
| **Base** | Monthly basic pay in the company's currency |
| **Income Tax Slab** | Required only for countries whose income tax comes from an HRMS slab (Zambia, Malawi, Tanzania, Rwanda, Burundi, Nigeria, Mozambique, Angola). For Kenya, leave blank — PAYE is computed by the Kenya calculator, not from a slab. See the country page. |
| **Payroll Country** (optional) | Override only if this assignment uses a different country from the Employee record; see [Country Resolution](../getting-started/country-resolution.md#setting-the-salary-structure-assignment-override) |

3. Save and submit the assignment.

![Submitted Salary Structure Assignment HR-SSA-26-03-00001 for a Kenya employee](../images/salary-structure-assignment-01-form.png)

## Step 3: Verify on a test Salary Slip

Before running the full payroll, create a draft Salary Slip manually:

1. Go to **Payroll → Salary Slip → New**.
2. Select the employee and the payroll period.
3. Set the posting date and period, then save the slip; HRMS fetches the structure and the engine computes the deductions.
4. Open the **Earnings & Deductions** tab and confirm:
   - Statutory deduction rows are present.
   - Amounts look correct for the declared basic pay.
5. Discard this test slip (delete or leave as draft — do not submit).

## Country-specific salary structures

The app installs a pre-built `Salary Structure` template for each country that includes the statutory deduction components. You can use these templates directly or build custom structures, but the template is the easiest starting point.

```
Kenya Payroll Template (KES)
  Earnings:  Basic Salary  [formula: base]
  Deductions: PAYE, NSSF Employee, SHIF, Housing Levy
  (Employer contributions: NSSF Employer, Employer Housing Levy, NITA — added by engine at runtime)
```

The engine appends any missing statutory components at slip-save time, so you do not have to include every deduction in the structure manually. However, pre-including them ensures they appear in the correct order on the slip.

## Changing a salary structure assignment

To change an employee's structure mid-year (e.g. after a promotion that changes their salary component mix):

1. Create a **new** Salary Structure Assignment with the updated structure and the new `From Date`.
2. Do not cancel or modify the old assignment — it remains valid for its period.

The engine uses the assignment active on the `posting_date` of each Salary Slip.
