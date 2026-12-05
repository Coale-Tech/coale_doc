---
title: Error messages
order: 50
---

The messages below are the validation and permission errors that Education Kenya itself raises, grouped by area. Each one is shown as the screen shows it, with `{0}`, `{1}` standing for values such as a document name or date that the app fills in. Messages from Frappe, ERPNext and Education (for example mandatory-field errors) are not listed. The **Raised by** column is the Python function that raises it; developers can search for it in the app source.

The workflow page for each area explains when the message appears and what to do. 276 distinct messages are listed.


## Installation

See [Installation](../getting-started/installation.md).

| Message | Raised by |
|---|---|
| Frappe Education app is required but not installed. Please install it first: bench get-app education && bench --site [site] install-app education | `before_install` |

## Learner identifiers

See [Learner identifiers](../workflows/learner-identifiers-and-profiles.md).

| Message | Raised by |
|---|---|
| Only Academic Admin, Head Teacher or Education Manager may change Kenyan learner identifiers. | `validate_identifiers` |
| {0} must be a whole number in its allowed range (year: 1000–9999; score: 0–500). | `validate_identifiers` |

## Student transitions

See [Student transitions](../workflows/student-transitions.md).

| Message | Raised by |
|---|---|
| A student cannot leave before joining on {0}. | `validate` |
| From CBC Level is required for {0}. | `validate` |
| To CBC Level is required for {0}. | `validate` |

## Fees and billing

See [Fees and billing](../workflows/fees-and-billing.md).

| Message | Raised by |
|---|---|
| Fee Schedule category {0} does not match Fee Structure {1}, which is for category {2}. | `validate_schedule_category` |
| Set the Student Category (or the Boarder Status on student {0}) before enrolling them in {1}. Fee Schedules bill Day Scholars and Boarders by this category. | `set_enrollment_category` |
| Student Category is required on a Fee Structure so Day Scholars and Boarders are billed from separate structures. | `validate_kenya_fee_structure` |
| Student Category is required: a Fee Schedule without one bills every enrolled student. | `validate_schedule_category` |

## Bursaries and pledges

See [Bursaries and pledges](../workflows/fee-pledges-and-bursaries.md).

| Message | Raised by |
|---|---|
| A different allocation already exists for this invoice | `allocate` |
| Allocation exceeds the award amount | `validate` |
| Amount exceeds the outstanding balance | `make_payment` |
| Amount must be positive with at most two decimal places | `money` |
| Award is outside its validity dates | `allocate` |
| Awards must start in Draft without allocations | `validate` |
| Configure company, currency, payment account, payment mode and cost center in Education Settings (Finance tab) | `settings` |
| Cost center belongs to another company | `settings` |
| Create a new pledge to change its parties or amount | `validate` |
| Create linked payments through the finance action | `validate_payment` |
| Due date cannot precede pledge date | `validate` |
| Education Student receivable Party Type must be configured | `make_payment` |
| Enter a valid amount | `money` |
| Fees belongs to another student | `validate` |
| Finance source links cannot be changed | `validate_payment` |
| Guardian is not linked to this student | `validate` |
| Invalid company or party for school finance payment | `validate_payment` |
| Invoice does not belong to this student's Customer | `invoice_for` |
| Only approved awards can be allocated | `allocate` |
| Only unallocated Draft awards can be deleted | `on_trash` |
| Payment account currency differs from school currency | `make_payment` |
| Payment amount differs from the award reservation | `validate_payment` |
| Payment party differs from its award student | `validate_payment` |
| Payment party differs from the pledge student | `validate_payment` |
| Payment pledge differs from its award | `validate_payment` |
| Payment references differ from the award reservation | `validate_payment` |
| Pledge belongs to another student | `validate` |
| Pledges with payments or reminder logs cannot be deleted | `on_trash` |
| Posted collection payments cannot be cancelled; use an authorised accounting reversal | `payment_rollup` |
| Receivable account company or currency differs from school settings | `make_payment` |
| Reminder days cannot be negative | `validate` |
| Reminder logs are maintained by the scheduler | `validate` |
| School currency must match the configured company's currency | `settings` |
| School finance payments must use school currency | `validate_payment` |
| Select a submitted Fees or Sales Invoice target | `invoice_for` |
| Select a submitted target with an outstanding balance | `invoice_for` |
| Select an enabled bank/cash account in the configured company | `make_payment` |
| Submitted award details are protected | `validate` |
| Target company or currency differs from school settings | `invoice_for` |
| Use Allocate to change award allocations | `validate` |
| Use the Allocate Bursary button to choose a target and create a draft Payment Entry | `validate` |
| Use the standard Payment Entry form for invoices with discounts or payment-term allocations | `make_payment` |
| Validity end cannot precede start | `validate` |

## Electronic collections

See [Electronic collections](../workflows/electronic-collections.md).

| Message | Raised by |
|---|---|
| A rejection reason is required | `reject` |
| Account reference must exactly match Student ID | `validate` |
| Another enabled channel already uses this provider and shortcode | `validate` |
| Channel account must be an enabled school bank/cash account | `validate` |
| Collection already has a Payment Entry | `post_approved` |
| Collection inbox audit records cannot be deleted | `on_trash` |
| Collection must be explicitly approved before posting | `validate_collection_payment` |
| Collections must enter as unmatched New inbox records | `validate` |
| Final collection records are protected | `validate` |
| Invalid student filter | `execute` |
| Invalid transaction time | `paybill_time` |
| Match the student and invoice before approval | `approve` |
| Missing transaction code | `ingest_paybill` |
| Mode of Payment must be enabled with the channel account as its account for the school company | `validate` |
| Not permitted | `paybill_channel` |
| Only matched collections may be approved | `validate` |
| Only unapproved collections can be matched | `match` |
| Original collection data is immutable | `validate` |
| Payment channel is disabled | `post_approved` |
| Payment differs from the approved collection | `validate_collection_payment` |
| Payment linkage and approval audit are maintained by the approval action | `validate` |
| Payment references differ from the approved collection | `validate_collection_payment` |
| Posting is only allowed through approval | `validate` |
| Rejection reason is required | `validate` |
| Select exactly one Fees or Sales Invoice target | `validate` |
| This collection cannot be rejected | `reject` |
| Transaction time is outside the accepted window | `paybill_time` |

## Library

See [Library](../workflows/library-circulation.md).

| Message | Raised by |
|---|---|
| A barcode is required. | `_clean_barcode` |
| A copy with circulation history cannot be deleted; mark it Withdrawn instead. | `on_trash` |
| A copy with circulation history cannot change its article or barcode. | `validate` |
| A waiver reason of up to 1000 characters is required. | `waive_fine` |
| Borrower type must be Student or Employee. | `issue_copy` |
| Circulation history cannot be deleted. | `on_trash` |
| Circulation history cannot be renamed or merged. | `before_rename` |
| Configure Company, Fee Account, Cost Center and the library Fine Item first. | `invoice_fine` |
| Employee fines are record-only and cannot be invoiced. | `invoice_fine` |
| Fine per day must be a non-negative number. | `calculate_fine` |
| Invalid borrower type. | `execute` |
| Invalid borrower. | `execute` |
| Invalid {0}. | `_text` |
| No library copy has this barcode. | `_copy_for_barcode` |
| Only a pending fine on a returned loan can be invoiced. | `invoice_fine` |
| Only a pending, uninvoiced fine can be waived. | `waive_fine` |
| Set a default Selling Price List in Selling Settings before invoicing fines. | `invoice_fine` |
| Set the default currency in Education Settings (Finance tab) first. | `issue_copy` |
| The Fine Item must be an enabled, non-stock sales item. | `validate` |
| The borrower has reached the loan limit. | `issue_copy` |
| The borrower must be an active Student or Employee. | `issue_copy` |
| The fine account and cost center must belong to the configured Company. | `invoice_fine` |
| The fine currency must match the configured school and Company currency. | `invoice_fine` |
| The student must have a linked Customer before invoicing. | `invoice_fine` |
| This copy does not have one active loan to return. | `return_copy` |
| This copy is not available. | `issue_copy` |
| Use Issue Copy to issue a library copy. | `validate` |
| Use an enabled income account and a non-group cost center for fines. | `invoice_fine` |
| Use the library Issue or Return action to change circulation status. | `validate` |
| Use the library Issue, Return, Waive or Invoice action. | `require_operation` |
| {0} does not exist. | `_lock` |
| {0} must be a positive whole number. | `validate` |

## Transport

See [Transport](../workflows/transport.md).

| Message | Raised by |
|---|---|
| A full boarder cannot have an Active transport subscription. | `validate_subscription` |
| A reason is required for a discount. | `net_fare` |
| An invoiced subscription cannot change its student, fare selection or discount. | `validate_subscription` |
| Configure {0} in Education Settings (Finance tab) before invoicing. | `create_invoice` |
| Discount approval is set by the server. | `validate_subscription` |
| Discount cannot exceed 100 percent. | `net_fare` |
| Discount cannot exceed the fare. | `net_fare` |
| Each fare needs a valid trip type and effective date. | `validate_fares` |
| End date cannot be before start date. | `validate_subscription` |
| Invalid discount type. | `net_fare` |
| Invoice linkage is set by the invoice action. | `validate_subscription` |
| Legacy fare conflicts with the baseline for route {0}. | `convert_transport_term_fee_to_fares` |
| No fare is effective for this trip type on the subscription start date. | `select_fare` |
| Only a Bursar or Head Teacher may change discount fields. | `validate_subscription` |
| Only an active subscription with a positive net fare can be invoiced. | `create_invoice` |
| Only one fare per trip type and effective date is allowed. | `validate_fares` |
| Route is required. | `route_summary` |
| Route, trip type and start date are required. | `get_fare` |
| Select a discount type before entering a discount. | `net_fare` |
| Select a trip type and start date. | `select_fare` |
| Subscription is required. | `create_invoice` |
| The fare of an invoiced subscription cannot change. Keep its effective fare history. | `validate_subscription` |
| The student must have a linked Customer before invoicing. | `create_invoice` |
| Transport cost center must belong to the configured company and cannot be a group. | `create_invoice` |
| Transport currency must match the configured company's currency. | `create_invoice` |
| Transport income account must be an enabled ledger account in the configured company. | `create_invoice` |
| Transport item must be an enabled non-stock sales item. | `create_invoice` |
| {0} must be a finite non-negative amount. | `nonnegative_amount` |
| {0} must be finite and between 0 and 999999999999. | `nonnegative_amount` |

## Teaching preparation

See [Teaching preparation](../workflows/scheme-lesson-and-exam-planning.md).

| Message | Raised by |
|---|---|
| A locked paper can only be released at or after its release time. | `validate_preparation` |
| A question used by an approved, locked or released paper is immutable. | `protect_question` |
| Add at least one examination question. | `validate_paper` |
| All examination question attachments must be private local files. | `_validate_question_resources` |
| An examination question attachment has a public copy; replace that resource. | `_validate_question_resources` |
| Attachments to approved, locked or released examinations are immutable. | `protect_file` |
| Duration must be greater than zero. | `validate_paper` |
| Each question must occur once and have positive marks. | `validate_paper` |
| Exam question resources must be private File attachments to that Question. | `_validate_question_resources` |
| Examination attachments cannot be detached or reassigned. | `protect_file` |
| Invalid Scheme of Work. | `scheme_weeks` |
| Make all Question attachments private before using the question in an examination. | `_validate_question_resources` |
| New teaching documents must start in Draft. | `validate_preparation` |
| Only Draft teaching documents may be deleted. | `prevent_preparation_delete` |
| Only an academic administrator may change the Instructor. | `validate_preparation` |
| Only locked or released examination papers may be printed. | `exam_print_questions` |
| Released examination papers are immutable. | `validate_preparation` |
| Return the document to Draft before changing its content. | `validate_preparation` |
| Scheme weeks must have distinct positive week numbers. | `validate` |
| Select a week belonging to the approved Scheme of Work. | `validate` |
| Select an approved Scheme of Work. | `scheme_weeks` |
| Select an approved scheme for the same Instructor and Course. | `validate` |
| Set a release time before approving an examination paper. | `validate_paper` |
| Strand {0} is not in the level {1}. | `validate_topic_curriculum` |
| Sub-strand {0} is not under the strand {1}. | `validate_topic_curriculum` |
| The examination release time has not been reached. | `validate_paper` |
| This attachment has a public copy; upload different confidential content. | `protect_file` |
| This document is read-only; use a Workflow action. | `validate_preparation` |
| This examination attachment is confidential. | `get_content` |
| This question belongs to a confidential examination. | `protect_question` |
| This quiz contains confidential examination questions. | `_check_exam_questions` |
| Upload examination attachments as private local files, not public files or URLs. | `protect_file` |
| You cannot use another instructor's confidential examination question. | `validate_paper` |
| You may only prepare documents for your linked Instructor. | `validate_preparation` |

## Timetable

See [Timetable](../workflows/timetable-generation.md).

| Message | Raised by |
|---|---|
| A Timetable Run name is required | `_guard` |
| A disabled Student Group cannot be scheduled | `validate_requirement` |
| Academic Term requires a valid start and end date | `_publish` |
| An empty timetable cannot be published | `_publish` |
| Availability day must match its period | `validate_availability` |
| Cannot replace linked Course Schedules: {0} | `_publish` |
| Course must match the course-based Student Group | `validate_requirement` |
| Generate the timetable before publishing | `_publish` |
| Invalid timetable filter | `execute` |
| Lesson counts and daily limits must be positive integers | `validate_requirement` |
| Lesson requirements changed; regenerate before publishing | `_validate_slots` |
| Maximum backtracks must be a nonnegative integer | `validate_run` |
| New timetable runs must be empty drafts | `validate_run` |
| No timetable requirements exist for this term's student groups | `_generate` |
| Published runs cannot be regenerated; create a new run | `generate` |
| Published timetable runs cannot be deleted | `protect_run_deletion` |
| Published timetable schedules can only be replaced by Publish | `protect_course_schedule` |
| Resolve all unplaced lessons before publishing | `_publish` |
| Scheduling inputs changed; regenerate this run before publishing | `_validate_slots` |
| Select a valid day and an end time after the start time | `validate_period` |
| Student Group course changed; regenerate before publishing | `_publish` |
| The run's term changed; reload and try again | `_publish` |
| The term has no date for one or more weekly slots; regenerate with matching periods | `_publish` |
| Timetable constraints changed; regenerate before publishing | `_validate_slots` |
| Use Generate or Publish to change a timetable run | `validate_run` |
| You may only change your own instructor availability | `validate_availability` |

## Pathways

See [Pathways](../workflows/pathway-choice-and-placement.md).

| Message | Raised by |
|---|---|
| A combination needs distinct subjects with a course on every row. | `validate_combination` |
| A first-choice combination is required. | `validate_choice` |
| A linked guardian's active Data Sharing consent is required before submission or placement. | `validate_choice` |
| A placed choice is the authoritative placement and cannot be edited. | `_validate_transition` |
| A submitted choice uses this combination. Create a new combination to change its subjects or track. | `validate_combination` |
| Approval and placement audit fields are server managed. | `validate_choice` |
| Capacity cannot be negative. | `validate_combination` |
| Capacity cannot be reduced below an existing year's placed count. | `validate_combination` |
| Confirm the draft track label with the school before enabling this combination. | `validate_combination` |
| Every combination subject must be Core or Elective. | `validate_combination` |
| First and second choices must be different combinations. | `validate_choice` |
| Head Teacher override placement requires a reason. | `validate_choice` |
| Invalid pathway choice input. | `choose_pathway` |
| KJSEA basis is protected. | `validate_choice` |
| New or draft choices must use the current academic year. | `validate_choice` |
| New pathway choices must start in Draft. | `_validate_transition` |
| Only one active pathway choice is allowed per student and academic year. | `validate_choice` |
| Only reviewers may prepare placement details after review. | `validate_choice` |
| Only the Head Teacher may give a placement override reason. | `validate_choice` |
| Only the Head Teacher may override placement. | `validate_choice` |
| Only the student or a linked guardian may edit or submit this choice. | `_validate_transition` |
| Select a placement combination first. | `validate_choice` |
| Select a track belonging to this pathway. | `validate_combination` |
| Set the Current Academic Year in Education Settings first. | `current_academic_year` |
| Student and academic year cannot be changed. | `validate_choice` |
| Student and first choice must be non-empty names. | `choose_pathway` |
| Student choices cannot be changed after submission. | `_validate_transition` |
| Student does not exist. | `validate_choice` |
| The combination must use a confirmed track in its pathway. | `_enabled_combination` |
| The selected subject combination is not available. | `_enabled_combination` |
| This placement requires a Head Teacher override with a reason. | `validate_choice` |
| This student is not linked to your account. | `choose_pathway` |
| Track labels must be non-empty and unique within a pathway. | `validate_pathway` |
| Update combinations using a track before renaming, removing or unconfirming it. | `validate_pathway` |
| You cannot perform this pathway workflow transition. | `_validate_transition` |
| Your pathway choice has already been submitted and is read-only. | `choose_pathway` |

## Parent portal and consent

See [Parent portal and consent](../workflows/parent-portal-and-consent.md).

| Message | Raised by |
|---|---|
| Choose grant or revoke. | `perform_action` |
| Consent history cannot be deleted. Record a revoked decision instead. | `on_trash` |
| Consent history cannot be edited. Create a new consent decision. | `validate_consent` |
| Guardian is not linked to this student. | `validate_consent` |
| Guardians must record consent through the portal. | `validate_consent` |
| Invalid action. | `perform_action` |
| Invalid consent decision. | `set_consent` |
| Invalid consent purpose. | `execute` |
| Invalid consent status. | `execute` |
| Invalid coverage filter. | `execute` |
| Invalid page size. | `pagination` |
| Invalid section. | `get_context` |
| Login audit records cannot be deleted. | `on_trash` |
| Login records are written only by the authenticated session hook. | `validate` |
| Only a linked guardian can record consent. | `set_consent` |
| Only this student's draft choice can be submitted. | `submit_pathway` |
| Page size must be between 1 and 100; start cannot be negative. | `pagination` |
| Please sign in to access your child's records. | `require_student` |
| USSD consent is unavailable until an aggregator is configured. | `validate_consent` |
| You are not linked to this student. | `require_student` |
| You may only record consent for your linked children. | `validate_consent` |

## Scheduled messages

See [Scheduled messages](../workflows/scheduled-messages.md).

| Message | Raised by |
|---|---|
| An audience guardian does not exist. | `validated_filters` |
| Audience filters must be a JSON object. | `validated_filters` |
| Choose between 1 and 1000 guardian IDs. | `validated_filters` |
| Class requires a student_group string. | `validated_filters` |
| Fees Balance requires minimum_balance and optional company. | `validated_filters` |
| Guardian List requires a non-empty guardians list. | `validated_filters` |
| Invalid audience. | `validated_filters` |
| Invalid company. | `validated_filters` |
| Message body is required. | `validate_message` |
| Minimum balance must be a positive number. | `validated_filters` |
| No linked guardians match the audience. | `schedule` |
| Only draft messages with a future send time can be scheduled. | `schedule` |
| Scheduled and dispatched messages cannot be deleted. | `on_trash` |
| Scheduled and dispatched messages cannot be edited. | `validate_message` |
| Student group does not exist. | `validated_filters` |
| Use Schedule to build the recipient list. | `validate_message` |

## Reports

See [Reports](../reports/README.md).

| Message | Raised by |
|---|---|
| Invalid student filter | `execute` |
| Report filters must be names, not filter expressions. | `execute` |

## Related

- [Troubleshooting](troubleshooting.md)
- [API reference](../developer/api-reference.md)
