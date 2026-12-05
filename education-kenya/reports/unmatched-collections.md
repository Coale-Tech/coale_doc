---
title: Unmatched Collections
order: 30
---

The **Unmatched Collections** report is the Bursar's inbox for M-Pesa Paybill payments that have not yet reached the ledger. It lists every [Electronic Collection](../reference/electronic-collection.md) that is still **New**, **Needs Review** or **Matched**, so the Bursar can match, approve or reject each one. Payments that are **Posted** or **Rejected** do not appear.

![Unmatched Collections report listing records in New, Needs Review and Matched states](../images/unmatched-collections-01-report.png)

## Who uses it

**Bursar** and **Head Teacher**. The user also needs the Electronic Collection **report** permission, which both roles have. Open it from the report search, or go to `/desk/query-report/Unmatched Collections`.

## Filters

| Filter | Type | Default | Effect |
|---|---|---|---|
| Student | Link (Student) | | Shows only the collections whose **Student** has been set. A collection that has not been matched to a student has no student, so it is hidden while this filter is used. |

## Columns

| Column | Description |
|---|---|
| Name | The Electronic Collection ID (`EDK-EC-#####`). Links to the record. |
| Channel | The [Payment Channel](../reference/payment-channel.md) the payment arrived on. |
| Transaction Code | The M-Pesa transaction code. |
| Account Reference | What the payer typed as the account number. A correct Student ID leads to an automatic match; `-` means the payer left it blank. |
| Student | The matched student, empty until the record is matched. |
| Amount | The amount received. |
| Received At | When the payment was made, in the site's time zone. |
| Status | `New`, `Needs Review` or `Matched`. |
| Rejection Reason | Empty for the listed records, because only open records are shown. |

## How it is calculated

The report reads the Electronic Collection records the user may see whose **Status** is `New`, `Needs Review` or `Matched`, newest first. Nothing is calculated: each row shows the stored values.

How to read it:

- **New**: the payment has just arrived and has not been matched yet. Press **Match Exact Student ID** on the record, or wait for the matching job.
- **Needs Review**: the account reference does not name a student, or the student has no single invoice that can take the amount. Fix it by hand or reject it.
- **Matched**: a student and one invoice were found. Open the record and press **Approve and Post Payment**, or reject it.

The steps are in [Electronic collections](../workflows/electronic-collections.md).

In the sandbox the report shows eleven open records: four **New** (one of them with a blank reference), five **Needs Review** (for example a mistyped student ID and a record with no account reference) and two **Matched** records (Sh 7,500 and Sh 12,000).

## Export and scheduling

Use the report menu **Export** (CSV or Excel), **Print** or **Pick Columns**. The report can also be emailed on a schedule with Frappe's **Auto Email Report**; the app does not schedule it.

> **Unverified:** the report was run as a user holding every role, not as a Bursar-only or Head Teacher-only user.

## Related pages

- [Electronic collections](../workflows/electronic-collections.md)
- [Electronic Collection](../reference/electronic-collection.md)
- [Payment Channel](../reference/payment-channel.md)
