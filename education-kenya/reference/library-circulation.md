---
title: Library Circulation
order: 370
---

A **Library Circulation** record is the history of one loan: which [Library Copy](library-copy.md) was lent, to which Student or Employee, when it was issued, when it is due, when it came back and what fine resulted. You never type into this record. It is created by **Issue by Barcode** or **Issue Copy**, closed by **Return by Barcode** or **Return Copy**, and its fine is settled by **Waive Fine** (Head Teacher) or **Create Draft Fine Invoice** (Bursar).

![Library Circulation list with Issue by Barcode, Return by Barcode and Overdue Library Items buttons, and an Overdue indicator on late loans](../images/library-circulation-01-list.png)

![An issued loan that is overdue, with the Return Copy button](../images/library-circulation-03-issued-form.png)

Open it from **Education → Library → Library Circulation**, or go to `/desk/library-circulation`.

## Fields

All fields are read-only in the form.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Copy | `copy` | Link → Library Copy | Yes | The copy lent (its barcode). List column. |
| Borrower Type | `borrower_type` | Select | Yes | `Student` or `Employee`. |
| Borrower | `borrower` | Dynamic Link → Borrower Type | Yes | The Student or Employee. The list shows the ID; the form shows the name. List column. |
| Issued On | `issued_on` | Datetime | Yes | Set when issued. |
| Due On | `due_on` | Date | Yes | Issue date plus **Loan Days** from [Library Settings](library-settings.md). List column. |
| Returned On | `returned_on` | Datetime |  | Set when returned. |
| Status | `status` | Select | Yes | `Issued` or `Returned`. Defaults to `Issued`. List column and indicator (an **Overdue** red indicator replaces it for Issued loans past their due date). |
| Currency | `currency` | Link → Currency | Yes | The school's default currency from Education Settings. |
| Fine Amount | `fine_amount` | Currency |  | Default 0. The fine recorded on return. |
| Fine Status | `fine_status` | Select |  | `None`, `Pending`, `Waived` or `Invoiced`. Default `None`. Restricted field (see Permissions). |
| Fine Invoice | `fine_invoice` | Link → Sales Invoice |  | The draft invoice created for the fine. Restricted field. |
| Waiver Reason | `waiver_reason` | Small Text |  | Shown when the fine is Waived. Restricted field. |
| Waived By | `waived_by` | Link → User |  | Shown when the fine is Waived. Restricted field. |
| Issued By | `issued_by` | Link → User | Yes | The Librarian who issued the copy. |

## Naming and type

- Named `EDK-LIB-{YYYY}-{#####}`, for example `EDK-LIB-2026-00151`. The title is the copy; it is searched by borrower and copy. Not submittable. Changes are tracked.
- Links to Library Copy, Student or Employee, Currency, User and Sales Invoice.
- The form has no Save button; the introduction reads *Issue or return copies by barcode from the Library Circulation list or a Library Copy.*

## Actions

| Action | Who | Where | Result |
|---|---|---|---|
| Issue by Barcode | Librarian | List header button. Opens a dialog with **Scan Barcode**, **Borrower Type** (Student by default) and **Borrower**, and an **Issue** button. | Creates a loan, sets the copy to Issued and returns `Copy issued.` |
| Issue Copy | Librarian | Library Copy form | Same, with only Borrower Type and Borrower asked. |
| Return by Barcode | Librarian | List header button | Closes the open loan for that barcode. |
| Return Copy | Librarian | Circulation form while Issued, or Library Copy form | Asks `Return this copy and calculate any overdue fine?`, then returns `Copy returned.` |
| Waive Fine | Head Teacher | Circulation form while Fine Status is Pending | Asks for a **Waiver Reason**, then returns `Fine waived.` |
| Create Draft Fine Invoice | Bursar | Circulation form while Fine Status is Pending, for Student borrowers | Asks `Create a draft invoice for the student's linked Customer? This does not post to the ledger.`, creates a **draft** Sales Invoice and returns `Draft fine invoice created; Bursar submission is required.` |
| Overdue Library Items | Staff | List header button | Opens the [Overdue Library Items](../reports/overdue-library-items.md) report. |

![Issue by Barcode dialog](../images/library-circulation-02-issue-by-barcode-dialog.png)

![A returned loan with a Pending fine, showing Waive Fine and Create Draft Fine Invoice](../images/library-circulation-04-returned-pending-fine.png)

![A loan whose fine has been invoiced, with the linked Sales Invoice](../images/library-circulation-05-fine-invoiced.png)

![A loan whose fine has been waived, with the reason and the user](../images/library-circulation-07-fine-waived.png)

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Librarian | Yes | Yes | Yes |  | Report, Print |
| Bursar | Yes | Yes |  |  | Report, Print |
| Head Teacher | Yes | Yes |  |  | Report, Print |
| Academic Admin | Yes |  |  |  | Report, Print |
| Instructor | Yes |  |  |  | Report, Print |
| Guardian | Yes |  |  |  | Print |
| Student | Yes |  |  |  | Print |

The fine fields (Fine Status, Fine Invoice, Waiver Reason, Waived By) are at permission level 1: Bursar and Head Teacher may read and write them; Academic Admin, Instructor and Librarian may only read them. Students and Guardians do not see them.

The "write" permission is nominal. A direct edit in the form or by API is refused with `Use the library Issue, Return, Waive or Invoice action.`, so every change goes through the four actions above. A Student or Guardian sees only loans whose borrower is one of their linked students. Nobody has Delete.

## Controller behaviour

### Issue

| Rule | Message |
|---|---|
| The barcode or borrower is blank | `Invalid barcode.` or `Invalid borrower.` |
| No copy has that barcode | `No library copy has this barcode.` |
| Borrower type is not Student or Employee | `Borrower type must be Student or Employee.` |
| The borrower is not an enabled Student or an Active Employee | `The borrower must be an active Student or Employee.` |
| The copy is not Available (Issued, Lost or Withdrawn) | `This copy is not available.` |
| The borrower already holds the maximum number of loans | `The borrower has reached the loan limit.` |
| No default currency | `Set the default currency in Education Settings (Finance tab) first.` |

### Return

The fine is the number of overdue **calendar days** (return date minus due date, never below zero) multiplied by **Fine per Overdue Day**, rounded to 0.01. If it is above zero **Fine Status** becomes `Pending`, otherwise `None`. A returned copy goes back to Available.

| Rule | Message |
|---|---|
| The copy has no single open loan | `This copy does not have one active loan to return.` |

### Waive and invoice

| Rule | Message |
|---|---|
| Waiver reason is empty or over 1000 characters | `A waiver reason of up to 1000 characters is required.` |
| Waiving a fine that is not Pending and uninvoiced | `Only a pending, uninvoiced fine can be waived.` |
| Invoicing a loan that is not a returned loan with a Pending fine | `Only a pending fine on a returned loan can be invoiced.` |
| Invoicing an Employee's fine | `Employee fines are record-only and cannot be invoiced.` |
| The student has no linked Customer | `The student must have a linked Customer before invoicing.` |
| Company, Fee Account, Cost Center or the Fine Item is not configured | `Configure Company, Fee Account, Cost Center and the library Fine Item first.` |
| The fee account or cost centre is unsuitable | `Use an enabled income account and a non-group cost center for fines.` |
| Fine currency differs from the configured currency | `The fine currency must match the configured school and Company currency.` |
| No default Selling Price List | `Set a default Selling Price List in Selling Settings before invoicing fines.` |
| Invoicing a loan that already has its invoice | `Fine invoice already exists.` (returns the existing invoice) |

The invoice is created from the Kenya settings in [Education Settings](../getting-started/education-settings.md) (company, default fee account, cost centre) and the Fine Item of [Library Settings](library-settings.md), as a **draft** with quantity 1 and the fine as its rate. The Bursar must review and submit it as with any other invoice; see [Fees and billing](../workflows/fees-and-billing.md).

### History protection

| Rule | Message |
|---|---|
| Changing a circulation by hand | `Use the library Issue, Return, Waive or Invoice action.` |
| Renaming or merging a circulation | `Circulation history cannot be renamed or merged.` |
| Deleting a circulation | `Circulation history cannot be deleted.` (for users without the delete right, Frappe's own "does not have doctype access" refusal appears first) |

### Library Receipt

A print format **Library Receipt** shows Copy / Barcode, Borrower Type, Borrower, Issued On, Due On, Returned On, Status, Recorded Fine and Issued By, and ends with *This receipt records circulation only and is not proof of payment. Any fine invoice requires Bursar approval.*

![Library Receipt print preview](../images/library-circulation-08-receipt.png)

> **Unverified:** the sandbox ran Waive Fine and Create Draft Fine Invoice as a user holding every role, not as separate Head Teacher and Bursar users. The draft invoice was not submitted. The sample loans were back-dated in the database to produce overdue fines.

## Related pages

- [Library circulation](../workflows/library-circulation.md)
- [Library Copy](library-copy.md)
- [Library Settings](library-settings.md)
- [Overdue Library Items report](../reports/overdue-library-items.md)
