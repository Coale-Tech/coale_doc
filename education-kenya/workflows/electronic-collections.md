---
title: Electronic collections
order: 100
---

This workflow brings fee payments made to the school's M-Pesa Paybill number into the books. Safaricom calls the school's site for every payment, the app records it in an inbox, tries to match it to a student and an invoice, and the Bursar approves each match. Approval creates and submits the Payment Entry, so nothing reaches the ledger without a person's decision.

## Goal

Every Paybill payment appears once in the **Electronic Collection** inbox, is matched to the right student and invoice or reviewed by hand, and becomes a submitted Payment Entry (with the M-Pesa code as its reference) after the Bursar approves it.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Bursar** matches, approves and rejects. **System Manager** sets up the **Payment Channel**. **Head Teacher** can read the inbox. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Education Settings | Finance tab: **Company**, **Default Currency**, **Cost Center**. Collections are matched only to invoices in this company and currency. See [Education Settings](../getting-started/education-settings.md). |
| Accounts | An enabled bank or cash account for the Paybill (for example `M-Pesa Paybill`) and a **Mode of Payment** that uses it. |
| Student IDs | Parents must enter the **Student ID** exactly as the **Account Number** when they pay (for example `EDU-STU-2026-00008`). |
| Invoices | Submitted Sales Invoices (or Fees) for the student, see [Fees and billing](fees-and-billing.md). |
| Worker | A running bench worker, so the automatic matching job can run. |
| Safaricom | A Paybill registered with Safaricom, with the two callback addresses below registered for it. |

## Steps

### 1. Create the Payment Channel

Open the **Payment Channel** list and choose **Add Payment Channel**. Choose the **Provider** `M-Pesa Paybill`, enter the Paybill **Shortcode**, the **Bank Account** and the **Mode of Payment**, enter the **Ingress Token** (a long random secret that only you and your integrator know) and tick **Enabled**. Save.

![A Payment Channel for an M-Pesa Paybill](../images/payment-channel-01-form.png)

Only one enabled channel is looked up per shortcode. The Ingress Token is stored encrypted and shows as dots on the form. See [Payment Channel](../reference/payment-channel.md).

### 2. Register the callback addresses with Safaricom

Register these two addresses for the Paybill as its **Confirmation URL** and **Validation URL**, replacing `<site>` with your site's public address and `<token>` with the channel's Ingress Token:

| Purpose | Address |
|---|---|
| Confirmation | `https://<site>/api/method/frappe_education_kenya.collections.ingest_paybill?token=<token>` |
| Validation | `https://<site>/api/method/frappe_education_kenya.collections.validate_paybill?token=<token>` |

Both take an HTTP `POST` with a JSON body in the format Safaricom sends for a C2B payment. The token goes in the address, not in the body.

### 3. What the school's site answers

| Case | HTTP status | Body |
|---|---|---|
| The payment is stored (or has been stored before) | 200 | `{"message":{"ResultCode":0,"ResultDesc":"Accepted"}}` |
| Validation call with a good token | 200 | `{"message":{"ResultCode":0,"ResultDesc":"Accepted"}}` (the validation address accepts every payment) |
| The payment is refused: missing `TransID`, an amount that is not positive with at most two decimal places, a `TransTime` that is not `YYYYMMDDHHMMSS` | 200 | `{"message":{"ResultCode":1,"ResultDesc":"Rejected"}, ...}` with the reason in `_server_messages` |
| `TransTime` older than 7 days or more than 5 minutes in the future | 200 | `ResultCode` 1 with `Transaction time is outside the accepted window` |
| Missing or wrong token, an unknown or disabled shortcode, or a request that is not a `POST` | 403 | `{"exc_type":"PermissionError", ...}` with the message `Not permitted` |
| More than 30 calls in a minute for the same `BusinessShortCode` and address | 429 | `{"exc_type":"RateLimitExceededError", ...}` |

The JSON fields the app reads are `TransID` (the M-Pesa code), `TransAmount`, `TransTime` (East Africa time), `BusinessShortCode`, `BillRefNumber` (the account number the payer typed), `MSISDN`, `FirstName`, `MiddleName` and `LastName`; the whole payload is also kept in **Raw Payload**. A repeated `TransID` is acknowledged and not stored twice. Failed token checks are written to the `education_kenya_paybill` log file.

### 4. Watch the inbox

Open the **Electronic Collection** list. Every call creates a record. **Status** is **New** until it is matched, then **Matched** or **Needs Review**.

![The Electronic Collection inbox](../images/electronic-collection-02-list.png)

**Received At** is shown in the site's time zone.

### 5. Match

The app matches each new collection by itself when the background job runs. To match by hand, open the record and press **Match Exact Student ID**. The rule is strict:

1. A Student whose ID equals the **Account Reference** exactly must exist (upper and lower case count).
2. The student must have exactly one submitted Sales Invoice or Fees document in the school's company and currency with an outstanding balance at least equal to the amount.

If both hold, the record becomes **Matched** with the student and invoice filled in. If the student is found but there are several (or no) candidate invoices, or the reference does not match any student, the record becomes **Needs Review**.

![A collection waiting for review: the student is known but two invoices could pay it](../images/electronic-collections-01-needs-review.png)

To resolve a **Needs Review** record, choose the **Student** whose ID is in the account reference and select the one **Sales Invoice** (or **Fees**), save, then use **Actions → Match Collection**. If the account reference does not name any student, **Reject** the record with a reason; the school's follow-up with the payer happens outside the system.

### 6. Approve and post

Open a **Matched** record, check the student, invoice and amount, and press **Approve and Post Payment**. Confirm `Approve this collection and submit its Payment Entry to the ledger?`. The message `Approved collection posted` appears, **Status** becomes **Posted**, and **Payment Entry**, **Approved By** and **Approved On** are filled in.

![A posted collection](../images/electronic-collections-02-posted.png)

The Payment Entry is a Receive entry for the full amount, paid to the channel's bank account with the channel's mode of payment, **Cheque/Reference No** equal to the M-Pesa code and **Reference Date** the time of payment.

![The Payment Entry created from the collection](../images/electronic-collections-03-payment-entry.png)

### 7. Reject

Press **Reject** on a **New**, **Matched** or **Needs Review** record and give a **Reason**. The record closes as **Rejected**. This does not refund the payer; any refund is handled outside the system.

### 8. Review what is waiting

The [Unmatched Collections](../reports/unmatched-collections.md) report lists the records still waiting for action (**New**, **Needs Review** and **Matched**), with the student and amount, so the Bursar can work through them in order.

## Other banks

The **Provider** list of a Payment Channel also offers **KCB** and **Co-operative Bank**, so a channel for those accounts can be recorded. At present only the M-Pesa Paybill callbacks above exist: the app has no callback address for KCB or Co-operative Bank, so payments through them are not brought in automatically.

> **Unverified:** the callbacks were tested with requests sent to the sandbox site by hand, not with Safaricom's own traffic, and Paybill registration with Safaricom was not carried out. Matching was run by the Bursar action, because the sandbox has no worker for the automatic job.

## What happens in the background

- The callback is public, so each request is checked against the channel for its shortcode and the secret token before anything is stored. The comparison runs in constant time.
- The record is saved first, then a matching job is queued on the `short` queue after the save commits.
- Duplicate calls with the same M-Pesa code are acknowledged and ignored, so Safaricom retries cannot create two collections.
- The original data of a collection (code, amount, sender, reference, time, payload) cannot be edited after the first save. Records cannot be deleted.
- Approval re-checks the student, invoice, company, currency and the channel before the Payment Entry is created, and re-checks the entry again before it is submitted. A posted collection's Payment Entry cannot be cancelled in the usual way; use an accounting reversal.
- Submitting the Payment Entry for a Sales Invoice triggers the [fee payment SMS](fees-and-billing.md) when the Customer has a mobile number and an SMS gateway is set.

## How to check it worked

1. A test payment appears in the **Electronic Collection** list within seconds, with the right amount, transaction code and account reference.
2. After matching, **Student** and **Sales Invoice** are filled in and the status is **Matched**.
3. After approval, the status is **Posted**, a Payment Entry is linked and the invoice's **Outstanding Amount** has dropped by the amount.
4. In the sandbox, collection `EDK-EC-00162` (Sh 3,000 for student `EDU-STU-2026-00008`, reference `DOCSF0021`) matched the one open invoice `ACC-SINV-2026-00006`, which went from Sh 7,000 to Sh 4,000 outstanding once Payment Entry `ACC-PAY-2026-00006` was submitted. Collection `EDK-EC-00163` (Sh 3,500 for student `EDU-STU-2026-00010`) went to **Needs Review**, because that student had two invoices that could take it.

## Common problems

| Message or symptom | Meaning and fix |
|---|---|
| Safaricom reports a failed callback; the site answers 403 `Not permitted` | The token in the registered address does not equal the channel's **Ingress Token**, the shortcode has no enabled channel, or the request is not a `POST`. |
| Safaricom reports a failed callback and the site answers 429 | More than 30 calls arrived for the shortcode in one minute. Wait a minute; the limit is per address. |
| Records stay **New** | No bench worker is running the matching job. Press **Match Exact Student ID** on each record, or start a worker. |
| The record is **Needs Review** | The reference does not equal a Student ID (a typo, a lower-case ID, a room number), the student has no suitable invoice, or has more than one. Fix the student and invoice by hand. |
| `Account reference must exactly match Student ID` | The **Student** you chose does not have the account reference as its ID. |
| `Select exactly one Fees or Sales Invoice target` | Choose one target, not both and not none. |
| `Select a submitted target with an outstanding balance` | The invoice is a draft, cancelled or already paid. |
| `Match the student and invoice before approval` | Match the record first. |
| `Payment channel is disabled` | Tick **Enabled** on the Payment Channel. |
| `A rejection reason is required` | Enter a reason before rejecting. |
| `This collection cannot be rejected` | Only **New**, **Matched** and **Needs Review** records can be rejected. |
| `Original collection data is immutable` | Do not edit the fields received from M-Pesa. |
| `Posted collection payments cannot be cancelled; use an authorised accounting reversal` | Ask the accountant for a reversing entry. |

## Related pages

- [Payment Channel](../reference/payment-channel.md)
- [Electronic Collection](../reference/electronic-collection.md)
- [Unmatched Collections report](../reports/unmatched-collections.md)
- [Fees and billing](fees-and-billing.md)
- [Education Settings](../getting-started/education-settings.md)
