---
title: Matter lifecycle
order: 10
---

A **Legal Case** is the matter record that everything else in Sheria hangs off: hearings, fees, invoices, documents, investigations and AI reviews all link back to it. This page follows one matter from opening to archive. Field-level detail is in [Legal Case](../reference/legal-case.md).

## 1. Open a matter

Go to **Legal Practice > Legal Case > New**. Name series `CASE-.YYYY.-.#####`, for example `CASE-2026-00345`.

![Legal Case form, Details tab](../images/matter-lifecycle-01-case-details.png)

Only **Case Type** and **Client** are required. Fill in the rest as it becomes known.

| Tab | What you enter |
|---|---|
| Details | Case Type, Client (a Customer), Assigned Lawyer (an Employee), Practice Area, Status, a free-text description, the Legislation table and the Case Documents table. |
| Parties & Court | Appellants and Respondents (party name and party type), the Court, the Judges table, the Court Case Number, the e-filing tracking fields, Our Lawyers and Opposition Lawyers. |
| Timeline | Filing, Opening, Deadline and Closed dates, Outcome, Judgement and Judgement Date, the Result History table and the read-only Status History table. |
| Financials | Expected Fee, Billing Type and the read-only Sales Order link. |
| AI Review | Read-only output of the [AI case reviewer](ai-case-reviewer.md). |
| Correspondence | Emails exchanged on the case. |
| Files | The case documents held in Frappe Drive. |

![Parties and Court tab](../images/matter-lifecycle-02-parties-court.png)

On save Sheria:

1. Sets **Case Year** from the Filing Date.
2. Appends a row to the Status History table whenever the Status changed.
3. Applies any ERPNext Service Level Agreement that matches the case.

After the first save it queues a background job that creates the case's Drive folder, so files uploaded later are filed under the matter. If the AI review is enabled in [Sheria Settings](../getting-started/sheria-settings.md), a review is also queued.

![Timeline tab](../images/matter-lifecycle-03-timeline.png)

## 2. Statuses

| Status | Meaning | Set by |
|---|---|---|
| Open | Matter registered. | Default. |
| In Progress | Work under way. | You. |
| Hearing Scheduled | At least one future hearing exists. | Automatically when a [Case Hearing](hearings-and-reminders.md) is created. |
| Ready for Review | All tasks on the case are done. | Automatically when every Task linked to the case is Completed or Cancelled. |
| Pending Judgement | Waiting for the court's decision. | You. |
| Judgement Delivered | The court decided. | Automatically when a hearing outcome is Granted or Denied. |
| Closed | The matter is finished. | You. |
| Archived | Out of day-to-day view. | The monthly archive job, or you. |

The automatic changes never overwrite a later stage: a new hearing does not move a case that is already Ready for Review, Pending Judgement, Judgement Delivered, Closed or Archived. Each change is recorded in the Status History table.

## 3. Work the matter

### Create menu

![Create menu on the Legal Case form](../images/matter-lifecycle-07-create-menu.png)

| Action | What it does |
|---|---|
| Generate Document | Pick a [Legal Document Template](../reference/legal-document-template.md), fill any manual merge fields, and Sheria attaches the generated HTML to the case. |
| Sales Order | Shown while the case has none. Asks for the Agreed Fee and Payment Stages and creates a submitted Sales Order. See [Billing and invoicing](billing-and-invoicing.md). |
| Generate Invoice | Builds a Sales Invoice from the case's unbilled Legal Fees. |
| Add Legal Fee | Opens a new [Legal Fee](../reference/legal-fee.md) for this case. |

### Other menus

| Menu | Actions |
|---|---|
| Documents | **Upload Document** and **Open Drive Folder**. See [Document intelligence and Drive](document-intelligence-and-drive.md). |
| Email | **Send Email** opens a composer with an "Enhance with AI" helper. Sent mail is stored on the Correspondence tab. |
| AI | **Run AI Review** (**Re-run AI Review** once a review exists). See [AI case reviewer](ai-case-reviewer.md). |

The form header shows indicators for the AI review status and for billing (Outstanding, Billed, Paid).

![Financials tab](../images/matter-lifecycle-04-financials.png)

### Hearings, tasks and time

- Schedule hearings from the case or from **Case Hearing > New**; see [Hearings and reminders](hearings-and-reminders.md).
- Link ERPNext **Tasks** to the case with the *Legal Case* custom field. When every task of a case is Completed or Cancelled, the case moves to Ready for Review.
- Record time on a **Timesheet** and set *Legal Case* on the time row. The billing rate comes from the lawyer's Employee record. See [Billing and invoicing](billing-and-invoicing.md).
- Investigations and IP registrations also link to the case; see [Investigations and IP registrations](investigations-and-ip.md).

## 4. Find matters

The list view shows a coloured status indicator. Two bulk actions are available on selected rows: **Assign Lawyer** and **Change Status**. For a lawyer-by-lawyer or status summary use the [Case Status Report](../reports/case-status-report.md).

![Legal Case list](../images/matter-lifecycle-08-case-list.png)

## 5. Close and archive

1. Record the **Outcome**, **Judgement** and **Judgement Date** on the Timeline tab.
2. Set **Status** to Closed and fill **Closed Date**.
3. Bill any remaining fees, and settle the client's trust balance (see [Trust accounting](trust-accounting.md)).

The monthly job `archive_old_cases` moves Closed cases whose Closed Date is older than **Archive After Years** (default 2) to Archived. A case set to Closed without a Closed Date is never archived by the job.

## Matters that start elsewhere

| Source | What happens |
|---|---|
| A [Service Request](client-intake-and-services.md) set to Approved | A Legal Case is created automatically. |
| An ERPNext **Opportunity** set to Converted | A Customer is created if needed and a Legal Case is created, copying practice area, billing type, case type, assigned lawyer and the opportunity amount as Expected Fee. |
| The e-filing import | Cases are created or updated from the judiciary portal data. See [E-filing import](../administration/api-reference.md#e-filing-import). |

## Common messages

| Message | Cause |
|---|---|
| `Case {0} already has Sales Order {1}.` | A case can have one Sales Order. |
| `Set a client on the case before creating a Sales Order.` | The Client field is empty. |

More in [Error messages](../administration/error-messages.md).

## Related pages

- [Legal Case reference](../reference/legal-case.md)
- [Hearings and reminders](hearings-and-reminders.md)
- [Case Status Report](../reports/case-status-report.md)
