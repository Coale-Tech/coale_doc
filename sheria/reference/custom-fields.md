---
title: Custom fields on ERPNext documents
order: 250
---

Installing Sheria adds fields to standard ERPNext and HRMS documents so that lawyers, leads, tasks and timesheets connect to cases. They are Custom Fields in the module *Legal Practice*; you can find them in **Customize Form**. Installation creates 53 of them.

## Employee

Fields appear in a **Legal Details** section. Most are shown only when **Is Lawyer** is ticked.

| Field | Type | Notes |
|---|---|---|
| Is Lawyer (`is_lawyer`) | Check | Marks the employee as a lawyer. |
| Lawyer Type (`lawyer_type`) | Select | Advocate, Senior Counsel, Junior Counsel, Paralegal, Legal Assistant, Managing Partner. |
| Admission Number, Admission Date | Data, Date | Bar admission details. |
| Practice Areas (`practice_areas`) | Table MultiSelect | Links to [Practice Area](practice-area.md). |
| Hourly Billing Rate (`hourly_billing_rate`) | Currency | Used to price timesheet rows linked to a case. See [Billing and invoicing](../workflows/billing-and-invoicing.md). |
| Consultation Fee, Retainer Fee | Currency | Reference fees. |
| Law Degree, Law School, Years of Experience, Notable Cases | Data, Int, Text | Qualifications. |
| Total Cases, Closed Cases, Close Rate (%), Total Billable Hours, Total Fees Generated, Metrics Last Updated | read-only | Refreshed weekly by a scheduled job. See [Scheduled jobs](../administration/scheduled-jobs.md). |

## Lead and Opportunity

A **Legal Details** section on both documents:

| Field | Type |
|---|---|
| Client Type | Select: Individual, Company, Government, NGO, Trust, Partnership |
| KRA PIN | Data |
| ID/Passport Number | Data |
| Company Registration Number | Data |
| Practice Area | Link to Practice Area |
| Case Priority | Select: Low, Medium, High, Urgent |
| Confidentiality Agreement Signed | Check |

Opportunity also has **Assigned Lawyer** (Employee), **Case Type**, and a **Billing** section with **Billing Type** (Fixed, Hourly, Retainer, Contingency, Pro Bono) and **Payment Terms** (a Payment Terms Template).

## Task

| Field | Type | Notes |
|---|---|---|
| Legal Case (`legal_case`) | Link | Ties the task to a case; the *Task Assigned - Legal* notification only fires for tasks with a case. |
| Case Title | Data, read-only | |
| Task Type | Select | Research, Drafting, Review, Client Meeting, Court Preparation, Document Collection, Negotiation, Administrative. |
| Estimated Hours | Float | |

## Timesheet

**Legal Case** on the Timesheet and on each Timesheet Detail row. Rows with a case are priced from the employee's hourly billing rate when the timesheet is saved and are flagged billable.

## Customer

A **Trust Account** section with the read-only **Trust Balance**. It is kept up to date by [Trust Account Transactions](trust-account-transaction.md).

## Permissions added to other documents

Sheria also grants the Legal Admin and Lawyer roles access to a few supporting documents, so the intake and reminder features work without System Manager rights:

| Document | Legal Admin | Lawyer |
|---|---|---|
| Service Level Agreement | Read, write, create, delete | Read |
| Issue Priority | Read, write, create, delete | Read |
| Assignment Rule | Read, write, create, delete | Read |
| Email Account | Read, write, create, delete | none |
| Holiday List | Read | none |
| WhatsApp Templates | Read | Read |
