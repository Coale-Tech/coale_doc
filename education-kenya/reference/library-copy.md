---
title: Library Copy
order: 360
---

A **Library Copy** is one physical copy of a book or other **Article** on the shelf, identified by a unique barcode. The copy's **Status** shows whether it can be lent. The Education **Article** record holds the catalogue data (title, author); the Kenya app adds ISBN, call number, publisher and edition to it. Lending and returning are done with the **Issue Copy** and **Return Copy** actions, which create and close a [Library Circulation](library-circulation.md) record.

![Library Copy list with three Available and three Issued copies](../images/library-copy-01-list.png)

![An Available Library Copy with the Issue Copy button](../images/library-copy-02-available-form.png)

Open it from **Education → Library → Library Copy**, or go to `/desk/library-copy`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Article | `article` | Link → Article | Yes | The catalogue entry this copy belongs to. List column. |
| Barcode | `barcode` | Data | Yes | Unique. It is also the record's name (for example `LIB-0004`), so it is what you scan. Leading and trailing spaces are removed. List column. |
| Status | `status` | Select | Yes | `Available`, `Issued`, `Lost` or `Withdrawn`. Defaults to `Available`. `Issued` is set only by the Issue action. List column and indicator. |
| Condition | `condition` | Small Text |  | Free text, for example `Good` or `Cover torn`. |

### Fields the app adds to Article

The library setup adds four fields to the stock Article DocType (see [Custom fields](custom-fields.md)). They sit between **Author** and **Content**.

| Field label | Fieldname | Type |
|---|---|---|
| ISBN | `kenya_isbn` | Data |
| Call Number | `kenya_call_number` | Data |
| Publisher | `kenya_publisher` | Data |
| Edition | `kenya_edition` | Data |

![Article form with the ISBN, Call Number, Publisher and Edition fields added by the app](../images/library-copy-04-article-form.png)

## Naming and type

- Named by the barcode (`field:barcode`); the title is the barcode and it is searched by barcode and article. Not submittable. Changes are tracked.
- Links to Article. Linked from [Library Circulation](library-circulation.md) (`copy`).

## Buttons on the form

A user with the **Librarian** role sees:

| Button | When | What it does |
|---|---|---|
| Issue Copy | Status is Available | Opens a dialog asking for **Borrower Type** (Student or Employee) and **Borrower**, then calls the Issue action for this barcode. |
| Return Copy | Status is Issued | Asks `Return this copy and calculate any overdue fine?`; on **Yes** calls the Return action for this barcode and opens the circulation record. |

![Issue Copy dialog opened from a Library Copy](../images/library-circulation-06-issue-dialog.png)

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Librarian | Yes | Yes | Yes | Yes | Report, Print |
| Bursar | Yes |  |  |  | Print |
| Head Teacher | Yes |  |  |  | Print |
| Academic Admin | Yes |  |  |  | Print |
| Instructor | Yes |  |  |  | Print |
| Guardian | Yes |  |  |  | Print |
| Student | Yes |  |  |  | Print |

Staff roles (Librarian, Bursar, Head Teacher, Academic Admin, Instructor) see every copy. A **Student** or **Guardian** user sees only copies that have a loan whose borrower is one of their linked students (a guardian's children, or the student's own record); other copies do not appear in their lists and cannot be opened. They can read and print but never change.

> **Unverified:** the Student and Guardian visibility rule was read in code only; no learner or guardian user logged in to the library.

## Controller behaviour

| Rule | Message |
|---|---|
| Barcode is empty | `A barcode is required.` |
| Creating a copy whose status is Issued | `Use Issue Copy to issue a library copy.` |
| Changing the Status between Issued and anything else by hand while a loan is open | `Use the library Issue or Return action to change circulation status.` |
| Changing the Article or Barcode of a copy that has any circulation history | `A copy with circulation history cannot change its article or barcode.` |
| Deleting a copy that has circulation history | `A copy with circulation history cannot be deleted; mark it Withdrawn instead.` |

A copy that is `Lost` or `Withdrawn` cannot be issued (`This copy is not available.`). A Librarian sets those two statuses by hand in the form.

## Related pages

- [Library circulation](../workflows/library-circulation.md)
- [Library Settings](library-settings.md)
- [Library Circulation](library-circulation.md)
- [Overdue Library Items report](../reports/overdue-library-items.md)
- [Custom fields](custom-fields.md)
