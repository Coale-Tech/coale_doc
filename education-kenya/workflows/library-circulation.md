---
title: Library circulation
order: 140
---

This workflow covers lending books to students and staff by barcode, taking them back, and settling overdue fines. The Librarian issues and returns copies, the Head Teacher may waive a fine, and the Bursar may turn a student's fine into a draft sales invoice.

## Goal

Every copy has a barcode and status, every loan is recorded with a due date, and overdue fines are either waived or sent to the Bursar as a draft invoice, with the history kept for good.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Librarian** issues and returns. **Head Teacher** waives fines. **Bursar** invoices fines. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Library Settings | Loan days, loan limits, fine per day and Fine Item. See [Library Settings](../reference/library-settings.md). |
| Education Settings | Default currency (Finance tab) and, for fine invoices, the Kenya company, default fee account and cost centre. See [Education Settings](../getting-started/education-settings.md). |
| Catalogue | An **Article** per title and one **Library Copy** per physical copy. |
| Borrowers | An enabled **Student**, or an Active **Employee**. A student needs a linked **Customer** before a fine can be invoiced. |

## Steps

### 1. Set the loan policy

Open **Education → Library → Library Settings**. Set **Loan Days**, **Maximum Student Loans**, **Maximum Staff Loans** and **Fine per Overdue Day**. To invoice fines, choose a **Fine Item** that is an enabled, non-stock sales item. Save.

![Library Settings](../images/library-settings-02-page.png)

### 2. Catalogue articles and copies

1. Open or create the **Article** (Education → Library). The app adds **ISBN**, **Call Number**, **Publisher** and **Edition**.
2. Open **Education → Library → Library Copy**, choose **Add Library Copy**, pick the **Article**, enter a unique **Barcode** and, optionally, the **Condition**. The status starts as **Available**.

![An Article with ISBN, call number, publisher and edition](../images/library-copy-04-article-form.png)

![Library Copy list](../images/library-copy-01-list.png)

![An Available copy with the Issue Copy button](../images/library-copy-02-available-form.png)

### 3. Issue a copy

1. In **Education → Library → Library Circulation**, choose **Issue by Barcode**.
2. Scan or type the **Barcode**, leave **Borrower Type** as Student (or choose Employee), pick the **Borrower** and choose **Issue**.
3. The message `Copy issued.` appears. The copy becomes **Issued** and the loan is due in **Loan Days**.

You can also open a Library Copy and press **Issue Copy**, which asks only for the borrower.

![Issue by Barcode dialog](../images/library-circulation-02-issue-by-barcode-dialog.png)

![Issue Copy dialog from a Library Copy](../images/library-circulation-06-issue-dialog.png)

![An issued copy on the Library Copy form with Return Copy](../images/library-copy-03-issued-form.png)

![The Library Circulation list showing an Overdue indicator](../images/library-circulation-01-list.png)

### 4. Return a copy

Choose **Return by Barcode** in the list and scan the barcode, or press **Return Copy** on the loan or the copy and confirm `Return this copy and calculate any overdue fine?`. The message `Copy returned.` appears and the copy is Available again. If it was late, the fine is **overdue calendar days × Fine per Overdue Day** and the loan's **Fine Status** becomes **Pending**.

![An overdue loan before return](../images/library-circulation-03-issued-form.png)

![A returned loan with a Pending fine](../images/library-circulation-04-returned-pending-fine.png)

### 5. Settle the fine

For a returned loan with a **Pending** fine, one of:

- **Waive (Head Teacher).** Press **Waive Fine**, give a **Waiver Reason** (up to 1000 characters) and choose **Waive**. Fine Status becomes **Waived**, with the reason and your user recorded.
- **Invoice (Bursar, students only).** Press **Create Draft Fine Invoice** and confirm. A **draft** Sales Invoice for the student's linked Customer is created (quantity 1, rate equal to the fine) and the Fine Status becomes **Invoiced**. The invoice must still be reviewed and submitted by the Bursar; see [Fees and billing](fees-and-billing.md).

Employee fines are record-only: they are never invoiced, and can be waived.

![A fine that has been invoiced](../images/library-circulation-05-fine-invoiced.png)

![A fine that has been waived](../images/library-circulation-07-fine-waived.png)

### 6. Chase overdue loans

Open the **Overdue Library Items** button in the Library Circulation list (or the report directly). It lists unreturned copies past their due date with an estimated fine; tick **Include Returned Copies with Recorded Fines** to see fines already recorded. See [Overdue Library Items](../reports/overdue-library-items.md).

![Overdue Library Items](../images/overdue-library-items-01-report.png)

### 7. Print a receipt (optional)

Open a loan and use **Menu → Print** with the **Library Receipt** format. It records circulation only and states it is not proof of payment.

![Library Receipt](../images/library-circulation-08-receipt.png)

## What happens in the background

- Issuing and returning lock the copy and borrower so two librarians cannot lend the same copy at once.
- The loan limit counts the borrower's open loans (Student: **Maximum Student Loans**; Employee: **Maximum Staff Loans**).
- A fine is calculated only when the copy is returned. Until then the report shows an estimate at the current rate.
- Circulation records cannot be edited by hand, renamed, merged or deleted. A copy with history cannot be deleted either: mark it **Withdrawn** instead.

## How to check it worked

1. The Library Copy status shows **Issued** after issue and **Available** after return.
2. The loan's **Status** is **Returned**, **Returned On** is filled and the fine and fine status match your calculation.
3. For an invoiced fine, the **Fine Invoice** link opens a draft Sales Invoice for the right Customer and amount.
4. The Overdue report lists open loans past their due date.

## Common problems

| Message | Meaning and fix |
|---|---|
| `No library copy has this barcode.` | The barcode is wrong or the copy is not catalogued. |
| `This copy is not available.` | The copy is already Issued, Lost or Withdrawn. |
| `The borrower has reached the loan limit.` | Return something first, or raise the limit in Library Settings. |
| `The borrower must be an active Student or Employee.` | The Student is disabled or the Employee is not Active. |
| `Borrower type must be Student or Employee.` | Pick Student or Employee. |
| `This copy does not have one active loan to return.` | The copy is not out, or has more than one open loan. Check the Library Circulation list. |
| `Set the default currency in Education Settings (Finance tab) first.` | Set it, then issue again. |
| `A waiver reason of up to 1000 characters is required.` | Write a reason. |
| `Only a pending, uninvoiced fine can be waived.` | The fine is already Waived or Invoiced. |
| `Employee fines are record-only and cannot be invoiced.` | Waive it, or deal with it outside the system. |
| `The student must have a linked Customer before invoicing.` | Link a Customer on the Student record. |
| `Configure Company, Fee Account, Cost Center and the library Fine Item first.` | Fill the Kenya fields in Education Settings and the Fine Item in Library Settings. |
| `Set a default Selling Price List in Selling Settings before invoicing fines.` | Set it in Selling Settings. |
| `Use the library Issue, Return, Waive or Invoice action.` | You tried to edit a loan directly; use the buttons. |
| `A copy with circulation history cannot be deleted; mark it Withdrawn instead.` | Change the copy's status to Withdrawn. |

> **Unverified:** waiving and invoicing were done as a user holding every role, not as separate Head Teacher and Bursar users. The draft fine invoice was never submitted. Overdue loans were created by back-dating loan dates in the database. No Guardian or Student logged in to view their loans.

## Related pages

- [Library Settings](../reference/library-settings.md)
- [Library Copy](../reference/library-copy.md)
- [Library Circulation](../reference/library-circulation.md)
- [Overdue Library Items report](../reports/overdue-library-items.md)
- [Fees and billing](fees-and-billing.md)
