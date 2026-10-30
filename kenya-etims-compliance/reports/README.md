---
title: Reports
order: 50
---

# Reports

The app ships nine Script Reports that surface eTIMS compliance data directly from the Frappe database. All reports are read-only; they query submitted documents and eTIMS-specific fields added by the app's custom fields.

| Report | Purpose | Section |
|---|---|---|
| [eTIMS Income/Expense Validation](etims-income-expense-validation.md) | Shows every submitted Sales Invoice and Purchase Invoice with its eTIMS transmission status and whether it is KRA-backed | [link](etims-income-expense-validation.md) |
| [eTIMS Payment Reconciliation](etims-payment-reconciliation.md) | Checks whether payments are linked to eTIMS-transmitted invoices | [link](etims-payment-reconciliation.md) |
| [eTIMS PLU Report](etims-plu-report.md) | Aggregates sales by item and tax code; the PLU (Price Look-Up) report required by KRA | [link](etims-plu-report.md) |
| [eTIMS Purchase Reconciliation](etims-purchase-reconciliation.md) | Side-by-side view of KRA purchase register entries vs local Purchase Invoices | [link](etims-purchase-reconciliation.md) |
| [eTIMS Stock Reconciliation](etims-stock-reconciliation.md) | Compares KRA stock movement records with local Stock Entry movements | [link](etims-stock-reconciliation.md) |
| [eTIMS Supplier Compliance](etims-supplier-compliance.md) | Per-supplier compliance status, score, PIN verification, and exposure | [link](etims-supplier-compliance.md) |
| [eTIMS VAT Return Preview](etims-vat-return-preview.md) | Monthly VAT return summary: output VAT, supported input VAT, and net payable | [link](etims-vat-return-preview.md) |
| [eTIMS X Daily Report](etims-x-daily-report.md) | Interim (X) report showing transactions since the last Z report | [link](etims-x-daily-report.md) |
| [eTIMS Z Daily Report](etims-z-daily-report.md) | End-of-day (Z) report for a specific date | [link](etims-z-daily-report.md) |

Open a report from the **Reports** card of the **eTIMS Compliance** workspace (`/app/etims-compliance`). The card links all nine reports, with labels without the "eTIMS" prefix, e.g. **X Daily Report**. You can also open a report directly at `/app/query-report/<Report Name>`, for example `/app/query-report/eTIMS X Daily Report`.

## Roles and access

Access comes from the `roles` table in each report's JSON. Frappe shows a report to a user who has at least one of these roles. The app's role installer (`installation/etims_roles.py`) does not add any report roles, so the eTIMS roles only reach the reports listed with them below.

| Report | Reference DocType | Roles |
|---|---|---|
| eTIMS Income Expense Validation | Sales Invoice | System Manager, Accounts Manager |
| eTIMS Payment Reconciliation | Payment Entry | System Manager, Accounts Manager |
| eTIMS PLU Report | Sales Invoice | System Manager, eTIMS Administrator, eTIMS Auditor |
| eTIMS Purchase Reconciliation | eTIMS Purchase Register Entry | System Manager, Accounts Manager |
| eTIMS Stock Reconciliation | Stock Ledger Entry | System Manager, Stock Manager |
| eTIMS Supplier Compliance | Supplier | System Manager, Accounts Manager, Purchase Manager |
| eTIMS VAT Return Preview | Sales Invoice | System Manager, Accounts Manager |
| eTIMS X Daily Report | Sales Invoice | System Manager, eTIMS Administrator, eTIMS Auditor |
| eTIMS Z Daily Report | Sales Invoice | System Manager, eTIMS Administrator, eTIMS Auditor |

For example, an eTIMS Auditor cannot open the VAT Return Preview unless they also hold Accounts Manager. To change this without editing the app, add rows in the report's **Roles** table from Desk (`/app/report/<Report Name>`). Frappe stores report role changes made in Desk on the Report document, and a later `bench migrate` that re-syncs the report JSON can overwrite them.

> **Unverified:** Whether `bench migrate` overwrites Desk-edited report roles depends on the report's `modified` timestamp versus the JSON file. This was not tested.

See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Export and scheduling

Every report can be exported with the report menu's **Export** action (Excel or CSV). To email a report on a schedule, create an **Auto Email Report** (`/app/auto-email-report`) pointing to the report, then set the frequency and recipients.

## Sample data

The screenshots on these pages were taken on the documentation site. Unless a page says otherwise, that site had no eTIMS-flagged transactions or KRA connection, so most reports show their empty state.
