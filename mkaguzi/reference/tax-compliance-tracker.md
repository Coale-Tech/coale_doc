---
title: Tax Compliance Tracker
order: 340
---

A Tax Compliance Tracker records one tax period's statutory filings and payments for Kenyan-style obligations: VAT, PAYE, withholding tax, NSSF and NHIF. It totals the amounts, checks that filing dates are not after payment dates, and produces a weighted compliance score from what has been filed and paid. Finance and compliance officers use it to see at a glance which returns and payments are still outstanding for a period.

**Module:** Compliance. **Kind:** tracks changes.

![Tax Compliance Tracker list view with a sample record](../images/tax-compliance-tracker-01-list.png)

![Tax Compliance Tracker form, Details tab with sample data](../images/tax-compliance-tracker-02-form.png)

## Naming

Naming rule `By "Naming Series" field`.

Title field: `tracker_id`.

Search fields: `tracker_id,tax_period`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-TXC-.YYYY.-.####` | Set once. |
| **Tracker ID** | `tracker_id` | Data |  |  |  | Read-only; TCT-<period> or a timestamp when no period is chosen. Read-only. Not copied. List view. |
| **Tax Period** | `tax_period` | Link | v |  | -> [Data Period](data-period.md) | Mandatory link to a Data Period; the create_tax_tracker_for_period method allows only one tracker per period. List view. List filter. |

### VAT - VAT Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **VAT on Sales** | `vat_on_sales` | Currency |  |  |  | Output VAT for the period; with VAT on Purchases it produces Net VAT Payable. |
| **VAT on Purchases** | `vat_on_purchases` | Currency |  |  |  | Input VAT for the period. |
| **Net VAT Payable** | `net_vat_payable` | Currency |  |  |  | VAT on Sales minus VAT on Purchases; read-only and may be negative (refund position). Read-only. |
| **VAT Return Filed** | `vat_return_filed` | Check |  |  |  | Worth 50 of the 100 VAT points in the compliance score. |
| **VAT Return Reference** | `vat_return_reference` | Data |  |  |  |  |
| **VAT Filing Date** | `vat_filing_date` | Date |  |  |  |  |
| **VAT Payment Date** | `vat_payment_date` | Date |  |  |  | With VAT Payment Amount, worth the other 50 VAT points. |
| **VAT Payment Amount** | `vat_payment_amount` | Currency |  |  |  | Must be non-zero for the VAT payment to count in the score. |
| **VAT Payment Reference** | `vat_payment_reference` | Data |  |  |  |  |
| **VAT Reconciliation** | `vat_reconciliation` | Attach |  |  |  |  |

### PAYE & WHT - PAYE Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total PAYE** | `total_paye` | Currency |  |  |  | Entered manually; reported as the PAYE amount in generate_compliance_report. List view. |
| **PAYE Return Filed** | `paye_return_filed` | Check |  |  |  | Worth 50 of the 100 PAYE points. |
| **PAYE Filing Date** | `paye_filing_date` | Date |  |  |  |  |
| **PAYE Payment Date** | `paye_payment_date` | Date |  |  |  | Worth the other 50 PAYE points. |
| **PAYE Payment Reference** | `paye_payment_reference` | Data |  |  |  |  |

### PAYE & WHT - Withholding Tax Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **WHT on Services** | `wht_on_services` | Currency |  |  |  |  |
| **WHT on Rent** | `wht_on_rent` | Currency |  |  |  |  |
| **WHT on Professional Fees** | `wht_on_professional_fees` | Currency |  |  |  |  |
| **Other WHT** | `other_wht` | Currency |  |  |  |  |
| **Total WHT** | `total_wht` | Currency |  |  |  | Sum of the four WHT component fields; read-only. Read-only. List view. |
| **WHT Return Filed** | `wht_return_filed` | Check |  |  |  | Worth 50 of the 100 WHT points. |
| **WHT Filing Date** | `wht_filing_date` | Date |  |  |  |  |
| **WHT Payment Date** | `wht_payment_date` | Date |  |  |  | Worth the other 50 WHT points. |

### Statutory Contributions - NSSF Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Employee Contributions** | `employee_contributions` | Currency |  |  |  |  |
| **Employer Contributions** | `employer_contributions` | Currency |  |  |  |  |
| **Total NSSF** | `total_nssf` | Currency |  |  |  | Employee plus employer contributions; read-only. Read-only. List view. |
| **NSSF Return Filed** | `nssf_return_filed` | Check |  |  |  | Worth 50 of the 100 NSSF points. |
| **NSSF Payment Date** | `nssf_payment_date` | Date |  |  |  | Worth the other 50 NSSF points. |

### Statutory Contributions - NHIF Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total NHIF** | `total_nhif` | Currency |  |  |  | Entered manually; reported as the NHIF amount in generate_compliance_report. List view. |
| **NHIF Return Filed** | `nhif_return_filed` | Check |  |  |  | Worth 50 of the 100 NHIF points. |
| **NHIF Payment Date** | `nhif_payment_date` | Date |  |  |  | Worth the other 50 NHIF points. |
| **Compliance Score** | `compliance_score` | Percent |  |  |  | Weighted filing and payment score minus 10 points per open Late Filing, Late Payment or Underpayment issue; read-only. Read-only. List view. |
| **Issues Identified** | `issues_identified` | Table |  |  | -> `Tax Issue` (child table) | Each open issue of type Late Filing, Late Payment or Underpayment lowers the score by 10. |

## Child tables

### Tax Issue

Child table in field `issues_identified` (**Issues Identified**).

One row in the Issues Identified table of a [Tax Compliance Tracker](tax-compliance-tracker.md): a problem found in the period (late filing, late payment, underpayment, documentation or other), its financial impact and resolution status.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Issue Type** | `issue_type` | Select | v |  | `Late Filing`, `Late Payment`, `Underpayment`, `Documentation`, `Other` |  |
| **Description** | `description` | Text | v |  |  |  |
| **Financial Impact** | `financial_impact` | Currency |  |  |  | Amount at stake, reported in generate_compliance_report; not summed anywhere. |
| **Resolution Status** | `resolution_status` | Select | v |  | `Open`, `Resolved` | Open or Resolved; Open issues of the three score-affecting types lower the tracker's score. |
| **Resolution Notes** | `resolution_notes` | Text |  |  |  |  |

- Open rows of type Late Filing, Late Payment or Underpayment each reduce the parent's Compliance Score by 10 points (floor 0); rows set to Resolved, and the Documentation and Other types, do not.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Compliance Officer | v | v | v |  | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Data Period](data-period.md): via `tax_period`

## Behaviour

- Tracker ID is generated by `autoname` when empty: `TCT-<Data Period name>` when a Tax Period is chosen, otherwise `TCT-` followed by the current timestamp with spaces, colons and hyphens removed.
- Net VAT Payable is VAT on Sales minus VAT on Purchases, calculated when both amounts are present (a value of 0 counts as present).
- Total WHT is the sum of WHT on Services, WHT on Rent, WHT on Professional Fees and Other WHT, treating blanks as 0.
- Total NSSF is Employee Contributions plus Employer Contributions, calculated when both are present.
- Compliance Score is calculated on every save from five components, each worth 50 points for the return being filed and 50 points for the payment being made: VAT weight 25% (payment counts only when both VAT Payment Date and VAT Payment Amount are set), PAYE 25% (PAYE Payment Date), WHT 20% (WHT Payment Date), NSSF 15% (NSSF Payment Date) and NHIF 15% (NHIF Payment Date). The score is therefore 0 to 100.
- Penalty for open issues: for each row in Issues Identified with Resolution Status `Open` and Issue Type `Late Filing`, `Late Payment` or `Underpayment`, 10 points are subtracted from the score, never below 0. Issue types `Documentation` and `Other`, and resolved issues, do not reduce the score.
- Date warnings: if the VAT, PAYE or WHT filing date is later than its payment date, a message is shown (`VAT filing date should be before or same as payment date`, `PAYE filing date should be before or same as payment date` or `WHT filing date should be before or same as payment date`). The save is not blocked. NSSF and NHIF dates are not compared.
- The DocType does not store deadlines, penalty amounts or interest; it records filed flags, dates and references, and the issue list. Deadlines for each obligation live on [Compliance Requirement](compliance-requirement.md) (Fixed Due Day or Due Days After Period).
- Whitelisted methods in `mkaguzi.compliance.doctype.tax_compliance_tracker.tax_compliance_tracker`: `create_tax_tracker_for_period(period_name)` (throws `Tax Compliance Tracker already exists for this period` when one exists), `get_compliance_summary_by_period(period_name=None)` and `generate_compliance_report(tracker_name)`. See the API reference.
- The DocType has no form script, workflow or scheduled job.
- Permissions: Chief Audit Executive and System Manager (full including delete), Compliance Officer and Audit Manager (create and write), Auditor (read, export, print, email), Audit Committee Member (read and print). The Compliance Officer role is also granted create, edit, submit and approve on this DocType by the role-permission patch.

## Related pages

- [Reference index](README.md)
