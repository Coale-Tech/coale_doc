---
title: Library Settings
order: 350
---

**Library Settings** is a single record that sets the loan period, the borrowing limits and the overdue fine for the school library. The values are read every time a [Library Copy](library-copy.md) is issued or returned, so a change applies to loans made from then on.

![Library Settings with a 7-day loan period, two loans per borrower and a fine of 10.00 per overdue day](../images/library-settings-02-page.png)

Open it from **Education → Library → Library Settings**, or go to `/desk/library-settings`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Loan Days | `loan_days` | Int | Yes | Default 14. A copy issued today is due in this many days. |
| Maximum Student Loans | `max_loans_student` | Int | Yes | Default 3. Most copies one Student may hold at once. |
| Maximum Staff Loans | `max_loans_staff` | Int | Yes | Default 5. Most copies one Employee may hold at once. |
| Fine per Overdue Day | `fine_per_day` | Currency | Yes | Default 0. Charged per overdue calendar day when a copy is returned. Zero means no fines. |
| Fine Item | `fine_item` | Link → Item |  | The Item used on the draft Sales Invoice for a student's fine. It must be an enabled, non-stock sales item. Required only when you want to invoice fines. |

A note at the top of the form reads: *Loan limits apply per borrower. Fines accrue by overdue calendar day on return. Employee fines are record-only; only the Bursar can create a student's draft invoice.*

## Naming and type

- Single DocType (one record, no list). Not submittable. Changes are tracked.
- Links to Item. Read by `library.issue_copy`, `library.return_copy` and `library.invoice_fine`. The company, fee account, cost centre and currency used when invoicing come from the Kenya tabs of [Education Settings](../getting-started/education-settings.md), not from here.

## Permissions

| Role | Read | Write |
|---|---|---|
| Librarian | Yes | Yes |
| Head Teacher | Yes | Yes |

## Controller behaviour

On save the app checks:

| Rule | Message |
|---|---|
| Loan Days, Maximum Student Loans or Maximum Staff Loans is not a positive whole number | `{field label} must be a positive whole number.` (for example `Loan Days must be a positive whole number.`) |
| Fine per Overdue Day is negative | `Fine per day must be a non-negative number.` |
| Fine Item is not an enabled, non-stock sales item | `The Fine Item must be an enabled, non-stock sales item.` |

## Related pages

- [Library circulation](../workflows/library-circulation.md)
- [Library Copy](library-copy.md)
- [Library Circulation](library-circulation.md)
- [Education Settings](../getting-started/education-settings.md)
