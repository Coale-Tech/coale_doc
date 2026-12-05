---
title: API reference
order: 30
---

Education Kenya exposes 27 whitelisted methods. Each is a Python function called through Frappe's method API. This page gives the path, HTTP verb, arguments, who may call it, what it returns and the exact error messages.

## Calling a method

| Item | Value |
|---|---|
| URL | `https://<site>/api/method/<dotted.path>` |
| Authentication | A logged-in session, or the header `Authorization: token <api_key>:<api_secret>` of a user whose roles allow the call. The two Paybill endpoints are the exception: they take no user and are authenticated by a token in the query string. |
| Verbs | The verb is fixed per method (`GET` or `POST`). Any other verb is rejected by Frappe. |
| Body | `POST` methods accept JSON or form fields named as in the argument tables. |
| Success | HTTP 200 with `{"message": <return value>}`. Most write methods return `{"ok": true, "name": "<document>", "message": "<text>"}`. |
| Failure | A validation error returns HTTP 417 with the text in `_server_messages`; a permission error returns HTTP 403. |

Example:

```bash
curl -X POST "https://school.example.com/api/method/frappe_education_kenya.library.return_copy" \
  -H "Authorization: token <api_key>:<api_secret>" \
  -H "Content-Type: application/json" \
  -d '{"barcode": "LIB-000123"}'
```

All dotted paths below start with `frappe_education_kenya.`.

## Collections (M-Pesa Paybill)

Module `collections`. See [Electronic collections](../workflows/electronic-collections.md) and [Electronic Collection](../reference/electronic-collection.md).

### `collections.ingest_paybill` (POST, guest)

Safaricom's C2B **confirmation URL**. Register it as `https://<site>/api/method/frappe_education_kenya.collections.ingest_paybill?token=<Ingress Token>`.

| Argument | Type | Notes |
|---|---|---|
| `BusinessShortCode` | string | Must match an enabled [Payment Channel](../reference/payment-channel.md) with provider **M-Pesa Paybill**. |
| `TransID` | string | Required. The transaction code. A repeat of a known `TransID` is acknowledged and ignored. |
| `TransAmount` | number | Amount received. |
| `TransTime` | string | `YYYYMMDDHHMMSS` in East Africa Time. Must be no older than 7 days and no more than 5 minutes in the future. |
| `BillRefNumber` | string | The account reference; matched against the Student ID. Blank becomes `-` and lands in **Needs Review**. |
| `FirstName`, `MiddleName`, `LastName`, `MSISDN` | string | Joined into the **Sender** field; `MSISDN` is used when no name is sent. |

Authentication: the `token` query argument must equal the channel's **Ingress Token**, compared in constant time. A wrong token, an unknown shortcode or a disabled channel returns a permission error `Not permitted` (HTTP 403) and writes `Paybill callback refused: shortcode=<code>` to the `education_kenya_paybill` log.

Rate limit: 30 calls per 60 seconds per `BusinessShortCode`.

Returns `{"ResultCode": 0, "ResultDesc": "Accepted"}` when the collection is stored (or already existed). A validation failure (missing `TransID`, `Invalid transaction time`, `Transaction time is outside the accepted window`) returns `{"ResultCode": 1, "ResultDesc": "Rejected"}`. An unexpected error returns the same rejection and writes an Error Log entry titled `Paybill ingest failed: <TransID>`. The new record is queued for matching on the `short` queue.

### `collections.validate_paybill` (POST, guest)

Safaricom's C2B **validation URL**. Same token check and rate limit as above. It accepts every payment, because unmatched references go to the Bursar for review. Returns `{"ResultCode": 0, "ResultDesc": "Accepted"}`.

### `collections.match` (POST)

| Argument | Type |
|---|---|
| `name` | Electronic Collection name |

Role: **Bursar**, with write permission on the collection. Allowed while the status is **New**, **Needs Review** or **Matched**; otherwise `Only unapproved collections can be matched`. Clears the student, invoice and fees links, then looks up a Student whose ID equals the account reference exactly. With a student, it picks a target only if exactly one submitted **Fees** record or **Sales Invoice** (not a return) of the school company and currency has an outstanding amount at least equal to the collection. The state becomes **Matched** when a student and one target are found, otherwise **Needs Review**. Returns `{"ok": true, "name": "<collection>", "message": "<status>"}`.

### `collections.approve` (POST)

Argument `name`. Role **Bursar**. A collection that is already **Posted** returns `Already posted` with the Payment Entry name. Any state other than **Matched** raises `Match the student and invoice before approval`. Otherwise it moves the workflow to **Approved**, which posts the Payment Entry, and returns `Approved collection posted`.

### `collections.reject` (POST)

Arguments `name` and `reason`. Role **Bursar**. A blank reason raises `A rejection reason is required`. Only **New**, **Matched** and **Needs Review** collections can be rejected, otherwise `This collection cannot be rejected`. Returns `Collection rejected`.

## Bursaries

### `bursary.allocate` (POST)

See [Bursary Award](../reference/bursary-award.md).

| Argument | Type | Notes |
|---|---|---|
| `award` | string | Bursary Award name. |
| `fees` | string | The target document name (a Fees or Sales Invoice). |
| `amount` | number | Amount to allocate. |
| `reference_doctype` | string | `Sales Invoice` (default) or `Fees`. |

Role **Bursar**, with write permission on the award. Creates a draft Payment Entry linked to the award and the award's pledge, appends an allocation row and moves the award to **Allocated**.

| Message | Cause |
|---|---|
| `Only approved awards can be allocated` | The award is not **Approved** or **Allocated**. |
| `Award is outside its validity dates` | Today is outside **Valid From** to **Valid To**. |
| `A different allocation already exists for this invoice` | A live allocation to the same target has another amount. |
| `Allocation exceeds the award amount` | The live allocations plus this one exceed the award. |

Repeating the same call with the same amount is safe and returns `Existing draft allocation`. A new allocation returns `Draft Payment Entry created; Bursar submission is required`.

## Library

Module `library`. See [Library circulation](../workflows/library-circulation.md).

| Method | Arguments | Role | Returns and messages |
|---|---|---|---|
| `library.issue_copy` | `barcode`, `borrower_type` (`Student` or `Employee`), `borrower` | **Librarian** with create permission on Library Circulation | `Copy issued.` Errors: `Borrower type must be Student or Employee.`, `The borrower must be an active Student or Employee.`, `This copy is not available.`, `The borrower has reached the loan limit.`, `Set the default currency in Education Settings (Finance tab) first.` |
| `library.return_copy` | `barcode` | **Librarian** with write permission | `Copy returned.` Calculates the fine from the due date and **Fine per Overdue Day**. Error: `This copy does not have one active loan to return.` |
| `library.waive_fine` | `circulation`, `reason` (1 to 1000 characters) | **Head Teacher** | `Fine waived.` Errors: `A waiver reason of up to 1000 characters is required.`, `Only a pending, uninvoiced fine can be waived.` |
| `library.invoice_fine` | `circulation` | **Bursar** | `Draft fine invoice created; Bursar submission is required.` plus an `invoice` key; if one exists, `Fine invoice already exists.` Errors include `Employee fines are record-only and cannot be invoiced.`, `Only a pending fine on a returned loan can be invoiced.`, `The student must have a linked Customer before invoicing.`, `Configure Company, Fee Account, Cost Center and the library Fine Item first.`, `The Fine Item must be an enabled, non-stock sales item.`, `Set a default Selling Price List in Selling Settings before invoicing fines.` |

All four return `{"ok": true, "name": "<circulation>", "message": ...}`.

## Messaging

### `messaging.schedule` (POST)

Argument `name` (a Scheduled Message). Roles **System Manager**, **Bursar**, **Head Teacher** or **Academic Admin**, with write permission. Builds the recipient list from the audience and filters, sets the status to **Scheduled** and returns `Message scheduled. Dispatch requires explicit site configuration.` Dispatch happens only when **Enable Scheduled Messages** is ticked on Education Settings.

| Message | Cause |
|---|---|
| `Only draft messages with a future send time can be scheduled.` | Status is not **Draft**, or **Send At** is in the past. |
| `Audience filters must be a JSON object.` | The filters text is not valid JSON. |
| `No linked guardians match the audience.` | The audience resolved to nobody. |

See [Scheduled messages](../workflows/scheduled-messages.md).

## Pathways

See [Pathway choice and placement](../workflows/pathway-choice-and-placement.md).

| Method | Verb | Arguments | Notes |
|---|---|---|---|
| `pathways.get_current_academic_year` | GET | none | Needs read permission on CBC Subject Combination. Returns `{"academic_year": "<name>"}`. |
| `pathways.choose_pathway` | POST | `student`, `first`, `second` (optional), `rationale` (optional) | Role **Guardian** or **Student**, linked to the student. Creates or updates the Draft [Student Pathway Choice](../reference/student-pathway-choice.md) for the current academic year. |

`pathways.choose_pathway` messages: `Student and first choice must be non-empty names.`, `Invalid pathway choice input.`, `This student is not linked to your account.`, `Your pathway choice has already been submitted and is read-only.` On success: `Pathway choice saved as Draft. Submit it using the workflow after guardian consent.`

## Parent portal

Module `portal`. All of these resolve the signed-in user as a guardian of the student (or the student's own user). They are described in [Parent portal and consent](../workflows/parent-portal-and-consent.md).

Common rules:

- Argument `student` is required. A guest or a user not linked to the student gets `Please sign in to access your child's records.` or `You are not linked to this student.` (HTTP 403).
- List methods take `start` (default 0, not negative) and `limit` (default 20, between 1 and 100); otherwise `Page size must be between 1 and 100; start cannot be negative.` A non-numeric value gives `Invalid page size.`
- A page is `{"data": [...], "start": n, "limit": n, "has_more": true|false}`.

| Method | Verb | Returns |
|---|---|---|
| `portal.fee_statement` | GET | `{"fees": <page>, "invoices": <page>}`. Each row has `name`, `posting_date`, `due_date`, `grand_total`, `outstanding_amount`, `currency`; submitted documents only. |
| `portal.pledges` | GET | `{"pledges": <page>, "bursaries": <page>}`. Pledge rows: `name`, `amount`, `due_date`, `met_amount`, `status`. Bursary rows: `name`, `amount`, `allocated_amount`, `valid_from`, `valid_to`, `workflow_state`. |
| `portal.library_items` | GET | A page of Library Circulation rows: `name`, `copy`, `issued_on`, `due_on`, `returned_on`, `status`, `fine_amount`. |
| `portal.timetable` | GET | A page of Course Schedule rows for the student's active groups: `name`, `course`, `instructor_name`, `schedule_date`, `from_time`, `to_time`, `room`. |
| `portal.results` | GET | A page of submitted Assessment Results with **Guardian Published** ticked: `name`, `course`, `academic_term`, `assessment_group`, `total_score`, `maximum_score`, `grade`. |
| `portal.set_consent` | POST | Arguments `student`, `purpose` (`Messaging`, `Photo`, `Trip`, `Data Sharing`), `granted` (true or false). Only a linked guardian may call it (`Only a linked guardian can record consent.`). Writes one Guardian Consent per linked guardian, with `captured_via` set to Portal. An invalid purpose or non-boolean value gives `Invalid consent decision.` Returns `Consent decision recorded.` |
| `portal.choose_pathway` | POST | Arguments `student`, `first`, `second`, `rationale`. Same as `pathways.choose_pathway` after the portal checks. |
| `portal.submit_pathway` | POST | Arguments `student`, `name`. Applies the **Submit Choice** workflow action to the student's own Draft choice. Error: `Only this student's draft choice can be submitted.` Returns `Pathway choice submitted for approval.` |

## Teaching

### `teaching.scheme_weeks` (GET)

Argument `scheme` (a Scheme of Work). Needs read permission. The scheme must be **Approved**, else `Select an approved Scheme of Work.` Returns a list of `{"name", "week_no", "topic"}`, one per week. See [Scheme of Work](../reference/scheme-of-work.md).

## Timetable

Both methods need the role **Academic Admin** and write permission on the run. A blank run name gives `A Timetable Run name is required`. See [Timetable generation](../workflows/timetable-generation.md).

| Method | Verb | Behaviour |
|---|---|---|
| `timetable.generate` | POST | Queues generation on the `long` queue (timeout 1500 s, one job per run). A published run gives `Published runs cannot be regenerated; create a new run`. Returns `Timetable generation queued`. |
| `timetable.publish` | POST | Publishes the run and creates the Course Schedules. Returns `Timetable published`. |

Both return `{"ok": true, "name": "<run>", "message": ...}`. Generation needs a running background worker.

## Transport

See [Transport](../workflows/transport.md).

| Method | Verb | Arguments | Role | Returns |
|---|---|---|---|---|
| `transport.get_fare` | GET | `route`, `trip_type`, `start_date` | Read permission on the Transport Route | `{"fee_amount": <number>}`: the fare in force on the start date. All three arguments are required: `Route, trip type and start date are required.` |
| `transport.route_summary` | GET | `route` | Read permission on the route and on Transport Subscription | `{"total_subscribers": n, "monthly_revenue": x}`. It counts Active subscriptions and divides their summed net amount by 3. |
| `transport.create_invoice` | POST | `subscription` | **Bursar** with write permission on the subscription and create on Sales Invoice | `{"ok": true, "name": "<invoice>", "message": ...}`. Returns `Invoice already linked.` if one exists. |

`transport.create_invoice` checks the Finance tab and raises `Configure {0} in Education Settings (Finance tab) before invoicing.` for any of company, cost centre, transport item, transport account and currency that is missing. Other messages: `Transport income account must be an enabled ledger account in the configured company.`, `Transport cost center must belong to the configured company and cannot be a group.`, `Transport item must be an enabled non-stock sales item.`, `Transport currency must match the configured company's currency.`, `The student must have a linked Customer before invoicing.`

## Related

- [Architecture](architecture.md)
- [Hooks and events](hooks-and-events.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
