---
title: Running Monthly Payroll for a Country
order: 10
---

This workflow covers creating a Payroll Entry for one company/country, generating and verifying Salary Slips, and submitting them. The example uses Kenya; two Payroll Entries already exist on the sample site (`HR-PRUN-2026-00001` for the sample company for Kenya, `HR-PRUN-2026-00002` for the sample company for Malawi).

## Prerequisites

- The country is enabled in [Payroll Africa Settings](../getting-started/payroll-africa-settings.md).
- All employees for the company have `payroll_country` set (or fall back to Company country). See [Country Resolution](../getting-started/country-resolution.md).
- Each employee has an active [Salary Structure Assignment](adding-employee-to-payroll.md).

## Step 1: Create a Payroll Entry

1. Go to **Payroll → Payroll Entry** (`/desk/payroll-entry`) and click **Add Payroll Entry**.
2. Set the fields:

| Field | Value |
|-------|-------|
| **Posting Date** | Any date in the payroll period (e.g. 2026-02-28) |
| **Company** | The company for this run (e.g. the sample company for Kenya) |
| **Payroll Frequency** | Monthly |
| **Start Date** | First day of the period (e.g. 2026-02-01) |
| **End Date** | Last day of the period (e.g. 2026-02-28) |
| **Currency** | Auto-filled from Company |
| **Payroll Payable Account** | Payroll Payable account for the company |

3. Click **Get Employees**. Employees whose active Salary Structure Assignment falls within the period appear in the **Employees** child table.
4. Verify the employee list, then click the primary button **Create Salary Slips**. HRMS saves and **submits the Payroll Entry** (`payroll_entry.js` calls `frm.save("Submit")`), and the entry's `on_submit` creates one **draft** Salary Slip per employee.

## Step 2: Salary Slips are generated and deductions computed

Frappe creates one draft Salary Slip per employee. Every time a slip is validated (created or saved), HRMS calls `apply_regional_deductions()`, which the app's Salary Slip class (`PayrollAfricaSalarySlip`) overrides to run the Payroll Africa engine:

1. Country is resolved (SSA → Employee → Company).
2. The engine checks that **Enable Payroll Africa** and the country's checkbox are on in Payroll Africa Settings.
3. The country calculator reads the current rates from the country Settings DocType and returns the statutory amounts. For Kenya these are `NSSF Employee`, `SHIF` and `Housing Levy`; `PAYE` is computed by HRMS from the Income Tax Slab `Kenya PAYE 2025` on the Salary Structure Assignment.
4. Employer-only components (`NSSF Employer`, `Employer Housing Levy`, `NITA`) are added as statistical rows (they do not reduce net pay).

![Kenya salary slip Earnings & Deductions tab showing computed deductions](../images/kenya-salary-slip-02-deductions.png)

The example slip above (gross KES 150,000) shows the computed amounts for January 2026.

## Step 3: Review slips

1. From the Payroll Entry, open the linked Salary Slips (Salary Slip list filtered by **Payroll Entry**).
2. Open individual slips. The **Details** tab shows employee, company, period and salary structure:

   ![Submitted Kenya Salary Slip, Details tab](../images/kenya-salary-slip-01-submitted.png)

3. On the **Earnings & Deductions** tab, check that all expected deduction components are present, the amounts fit the gross pay, and `PAYE` is non-zero for taxable earners.
4. Check the **Net Pay Info** tab for net pay and total deduction.
5. For countries whose income tax comes from an Income Tax Slab, the **Income Tax Breakup** tab shows HRMS's tax computation.

## Step 4: Submit the Salary Slips

Once all slips are reviewed, return to the Payroll Entry and click **Submit Salary Slip**. HRMS submits all draft slips of the entry and posts the payroll accrual Journal Entry. After that, **Make Bank Entry** appears for the payment step.

![Payroll Entry HR-PRUN-2026-00001 in Submitted status](../images/payroll-entry-01-form.png)

`HR-PRUN-2026-00001` on the sample site covers 2026-02-01 to 2026-02-28 for the sample company for Kenya: the entry is submitted (status **Submitted**), its 5 slips are submitted, the accrual Journal Entry `ACC-JV-2026-00001` was posted, and the form now offers **Make Bank Entry**.

`HR-PRUN-2026-00002` (sample company for Malawi, same period) shows what a failed submission looks like: the entry is submitted and its 5 slips were created, but **Submit Salary Slip** failed, so the slips are still drafts and the entry status is **Failed** with the error "Please set account in Salary Component Basic Salary". HRMS needs an account for the company on every salary component used (the **Accounts** table on each Salary Component); the components Payroll Africa creates have none. Add the accounts, then click **Submit Salary Slip** again.

## Salary Slip lifecycle

| Status | Description |
|--------|-------------|
| **Draft** | Slip created, deductions computed, can be edited. Each save re-runs the engine with the current rates. |
| **Submitted** | Slip is final and cannot be edited. Use **Cancel** to reverse it. |
| **Cancelled** | Slip reversed. |

Slips on the sample site (5 employees per sample company):

| Company | Period | Slips | Status |
|---------|--------|-------|--------|
| Kenya | January 2026 | 5 | Submitted (created individually, no Payroll Entry) |
| Kenya | February 2026 | 5 | Submitted (via `HR-PRUN-2026-00001`) |
| Malawi | January 2026, March 2026 | 5 each | Submitted |
| Malawi | February 2026 | 5 | **Draft** (via `HR-PRUN-2026-00002`) |
| Angola, Burundi, DR Congo, Mozambique, Nigeria, Rwanda, Tanzania, Uganda, Zambia | January 2026, March 2026 | 5 each | Submitted |

The example slip `Sal Slip/HR-EMP-00001/00001` is the January 2026 Kenya slip.

> **Warning:** **Submit Salary Slip** posts accounting entries. Never test it on a production site.

## Common errors

| Error | Likely cause | Fix |
|-------|-------------|-----|
| No deduction rows appear on the slip | Country not enabled in Payroll Africa Settings, or employee `payroll_country` is empty and company country is not supported | Enable the country; set `payroll_country` on the employee |
| `Payroll settings not found for <country>` | Returned by the [calculator API](deduction-calculator-api.md) when the country's Settings record is missing | Run `bench --site <site> migrate` so `after_migrate` re-creates the settings |
| Deduction row missing and an Error Log titled `Payroll Africa: Missing Salary Component` with "Salary Component '<name>' not found. Run Setup Wizard or bench migrate." | The component was deleted or never created; the engine skips the row instead of failing the slip | Run `bench --site <site> migrate` to re-trigger `after_migrate` |
| PAYE shows zero on a Kenya slip | The HRMS Income Tax Slab is not linked to the Salary Structure Assignment | Open the SSA and set **Income Tax Slab** to `Kenya PAYE 2025` |
| PAYE on a Kenya slip is far higher than KRA's tables (46,369.70 instead of about 34,822.85 on 150,000) | The shipped `Kenya PAYE 2025` slab holds monthly bands, but HRMS reads slabs as annual; the personal relief row has no effect | Re-enter the slab with annual bands; see [Changing Statutory Rates](changing-statutory-rates.md#updating-an-income-tax-slab-kenya-paye) |
