---
title: Overdue Library Items
order: 50
---

The **Overdue Library Items** report lists library copies that are past their due date and have not been returned, with the fine each has built up so far. It can also list returned copies that left a recorded fine, so the Bursar can see which fines are still Pending, Invoiced or Waived.

![Overdue Library Items report with two open overdue loans](../images/overdue-library-items-01-report.png)

## Who uses it

Librarian, Bursar, Head Teacher, Academic Admin and Instructor. The librarian uses it to chase borrowers; the Bursar uses the returned-with-fines view for invoicing. The user also needs the Library Circulation **report** permission.

Open it from the **Overdue Library Items** button on the Library Circulation list, or go to `/desk/query-report/Overdue Library Items`.

## Filters

| Filter | Type | Default | Effect |
|---|---|---|---|
| As Of | Date (required) | Today | Loans due before this date count as overdue, and overdue days and estimated fines are calculated up to this date. |
| Borrower Type | Select | | `Student` or `Employee`. |
| Borrower | Dynamic Link | | One Student or Employee. Pick the Borrower Type first. |
| Include Returned Copies with Recorded Fines | Check | Off | Also lists returned loans that have a fine above zero. |

## Columns

| Column | Description |
|---|---|
| Circulation | The [Library Circulation](../reference/library-circulation.md) record. Links to it. |
| Copy | The [Library Copy](../reference/library-copy.md). |
| Barcode | The copy's barcode. |
| Article | The article title. |
| Borrower Type | Student or Employee. |
| Borrower | The Student or Employee ID. |
| Due On | The loan's due date. |
| Returned On | Empty for open loans. |
| Overdue Days | Calendar days past due. |
| Estimated / Recorded Fine | Estimated for open loans, recorded for returned loans. |
| Fine Status | None, Pending, Waived or Invoiced. |
| Currency | The loan's currency. |

## How it is calculated

- **Rows:** every loan with status Issued and a due date earlier than **As Of**; plus, when the check box is on, every Returned loan with a fine amount above zero.
- **Overdue Days:** `(Returned On, or As Of if still out) − Due On`, never below zero.
- **Estimated / Recorded Fine:** for an open loan, overdue days multiplied by **Fine per Overdue Day** in [Library Settings](../reference/library-settings.md), rounded to 0.01; for a returned loan, the fine recorded when it came back.

The report adds the note *Unreturned fines are estimates at the current daily rate. Return the copy to record the fine. Employee fines are never invoiced.*

![The same report with returned copies and their recorded fines included](../images/overdue-library-items-02-with-returned-fines.png)

In the sandbox, the default view shows two open loans (a student's estimated fine of 40.00 and an employee's of 30.00). Turning on the check box adds three returned loans: one Invoiced (90.00), one Waived (50.00) and one Pending (30.00). The sandbox loans were back-dated in the database to produce overdue amounts.

## Export and scheduling

Use the report menu **Export** (CSV or Excel) or **Print**. Frappe's **Auto Email Report** can send it on a schedule; the app does not schedule it.

> **Unverified:** the report was run as a user with every role, not as a Bursar-only or Instructor-only user.

## Related pages

- [Library circulation](../workflows/library-circulation.md)
- [Library Circulation](../reference/library-circulation.md)
- [Library Settings](../reference/library-settings.md)
