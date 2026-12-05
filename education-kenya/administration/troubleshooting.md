---
title: Troubleshooting
order: 40
---

This page lists what you may see when Education Kenya does not behave as expected, with the cause and the fix. Start with [Known behaviours](#known-behaviours), then find your area. Each message is shown as the app writes it. Where a message contains `{0}`, the app puts a name or date there.

## Where to look first

| Check | Where |
|---|---|
| Error Log | `/desk/error-log`. Titles used by the app: `Incomplete NEMIS data for students`, `Transport vehicle compliance alerts`, `Exam Paper release failed: <paper>`, `Fee pledge reminder failed`, `Scheduled guardian message failed`, `Paybill ingest failed: <code>`, `Timetable generation failed`, `Frappe Education Kenya installation failed: ...`. |
| Scheduled jobs | See [Scheduled jobs](scheduled-jobs.md). |
| Settings | [Education Settings](../getting-started/education-settings.md), tabs School, Students, Finance and Communications. |
| Roles | [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Site log for paybill | `logs/education_kenya_paybill.log` in the bench. |

## Known behaviours

| Symptom | Cause | What to do |
|---|---|---|
| Opening a Transport Route shows a **Not permitted** dialog. Total Subscribers and Monthly Revenue stay empty. | The form requests the route totals with a method that only accepts a GET request, and the form sends a POST. | Close the dialog. The route still opens and saves normally. To read the totals, call the method with GET: `GET /api/method/frappe_education_kenya.transport.route_summary?route=<route>`. See [API reference](../developer/api-reference.md) and [Transport route](../reference/transport-route.md). |
| Saving a new Daily Meal Record shows a duplicate-entry message naming `MEAL-{YYYY-MM-DD}-<Meal Type>`. | The record name is built as `MEAL-{YYYY-MM-DD}-<Meal Type>`, so each Meal Type has one record. | Open the existing record for that Meal Type and update its date and quantities; the earlier values stay in the version history. See [Daily Meal Record](../reference/daily-meal-record.md) and [Meals and feeding](../workflows/meals-and-feeding.md). |
| **Create Draft Invoice** on a Transport Subscription reports a missing price list or currency, or a permission message. | The draft Sales Invoice takes its price list from the student's Customer or Customer Group, then from Selling Settings, and needs a Customer on the student. The user also needs the **Bursar** role and a role that can create Sales Invoices, such as **Accounts User**. | Set a default **Selling Price List** and its currency in **Selling Settings**, make sure the student has a linked Customer, and give the invoicing user **Bursar** plus **Accounts User**. See [Transport Subscription](../reference/transport-subscription.md#create-draft-invoice) and [Transport](../workflows/transport.md). |
| The MoE Return Submission shows no NEMIS, CSV or Excel file. | The submission is a tracking document. The app does not build upload files. The template fields **Report Query**, **Data Sources** and **NEMIS Upload Format** are stored settings that the app does not read. | Prepare the file with your own report or the MoE portal and use the submission to track status and due dates. See [MoE returns](../workflows/moe-returns.md). |
| The **Level Label** column on a CBC Performance Level Rubric row is empty and cannot be edited. | The app does not fill this field. | Use **Descriptor** and the score range to describe the level. See [CBC curriculum](../reference/cbc-curriculum.md). |
| A job or page is slow or times out. | This depends on the host: heavy load, a small worker pool or a large timetable. | Check server load and worker count. For timetables, see [Timetable](#timetable). |

## Install and settings

| Symptom or message | Cause | Fix |
|---|---|---|
| `Frappe Education app is required but not installed. Please install it first: bench get-app education && bench --site [site] install-app education` | The Education app is missing on the site. | Install Education, then install Education Kenya. See [Installation](../getting-started/installation.md). |
| Error Log `Frappe Education Kenya installation failed: ...` | An install step raised an error and the install was rolled back. | Read the error in the log, fix the cause and run the install again. |
| An orange alert on a Student: `UPIN (Unique Personal Identifier) is recommended for {0} per Kenya MoE requirements.` or `NEMIS number is recommended for {0} per Kenya MoE requirements.` | **Require UPIN** or **Require NEMIS Number** is on and the student has no value. The alert does not stop the save. | Enter the identifier on the Student, or switch the setting off. See [Learner identifiers and profiles](../workflows/learner-identifiers-and-profiles.md). |
| `{0} must be a whole number in its allowed range (year: 1000–9999; score: 0–500).` | A KJSEA year, assessment number or score is outside the range. | Enter a whole number in the range shown. |
| `Only Academic Admin, Head Teacher or Education Manager may change Kenyan learner identifiers.` | The user lacks one of those roles. The KEMIS ULI, SHA number and KJSEA fields are limited to them. | Ask a user with one of those roles to make the change. |
| A Kenya setting seems to do nothing. | Some Kenya settings are stored but no part of the app reads them. The settings the app uses are listed in [Education Settings](../getting-started/education-settings.md). | Use the settings that page marks as active. |
| A user with the role `Kenya System Administrator` cannot be created or assigned. | The app accepts that role name in its permission checks but does not create it. | Use System Manager, or create the role yourself in **Role**. |

## Fees and billing

| Message | Cause | Fix |
|---|---|---|
| `Student Category is required on a Fee Structure so Day Scholars and Boarders are billed from separate structures.` | The Fee Structure has no Student Category. | Choose Day Scholar, Boarder or another category. |
| `Student Category is required: a Fee Schedule without one bills every enrolled student.` | The Fee Schedule has no category. | Choose the category. |
| `Fee Schedule category {0} does not match Fee Structure {1}, which is for category {2}.` | The schedule and its structure disagree. | Pick a structure for the same category. |
| `Set the Student Category (or the Boarder Status on student {0}) before enrolling them in {1}. Fee Schedules bill Day Scholars and Boarders by this category.` | The Program Enrollment has no category and the student has no boarder status. | Set the category on the enrollment or the boarder status on the Student. |
| An orange alert: `Government-regulated fee structures should specify a CBC Level for MoE reporting.` | The structure has no CBC Level. The save still works. | Set the CBC Level when the structure is for MoE reporting. |

See [Fees and billing](../workflows/fees-and-billing.md).

## Fee pledges, bursaries and payments

| Message | Cause | Fix |
|---|---|---|
| `Configure company, currency, payment account, payment mode and cost center in Education Settings (Finance tab)` | A Finance setting is empty. | Fill them in. |
| `School currency must match the configured company's currency` and `Cost center belongs to another company` | The Finance tab mixes values from different companies or currencies. | Use one company and its own currency and cost center. |
| `Enter a valid amount` and `Amount must be positive with at most two decimal places` | The amount is not a number, is zero or negative, or has more than two decimals. | Enter a positive amount with at most two decimals. |
| `Select a submitted Fees or Sales Invoice target`, `Select a submitted target with an outstanding balance` | The target is a draft, cancelled or fully paid. | Choose a submitted invoice with a balance. |
| `Invoice does not belong to this student's Customer`, `Fees belongs to another student`, `Target company or currency differs from school settings` | The target belongs to someone else or to another company. | Choose the student's own invoice in the school's company and currency. |
| `Amount exceeds the outstanding balance`, `Allocation exceeds the award amount` | The amount is more than the invoice balance or the award. | Reduce the amount. |
| `Only approved awards can be allocated`, `Award is outside its validity dates` | The award is not approved, or today is outside **Valid From** and **Valid To**. | Approve the award or correct the dates. |
| `A different allocation already exists for this invoice` | The invoice already has an allocation from another payment. | Use the existing allocation or remove it first. |
| `Select an enabled bank/cash account in the configured company`, `Payment account currency differs from school currency`, `Receivable account company or currency differs from school settings`, `Education Student receivable Party Type must be configured` | The payment account or party setup does not match the school settings. | Correct the accounts in Education Settings and in ERPNext. |
| `Use the standard Payment Entry form for invoices with discounts or payment-term allocations` | The invoice has features the allocate action does not handle. | Create the Payment Entry in the standard form. |
| `Finance source links cannot be changed`, `Create linked payments through the finance action`, `Payment party differs from the pledge student`, `Payment pledge differs from its award`, `Payment amount differs from the award reservation`, `Payment references differ from the award reservation`, `Payment party differs from its award student`, `Invalid company or party for school finance payment`, `School finance payments must use school currency` | A Payment Entry linked to a pledge or award was edited so it no longer matches. | Create the payment again with **Allocate Bursary**. |
| `Posted collection payments cannot be cancelled; use an authorised accounting reversal` | The payment came from an approved electronic collection. | Reverse it with a journal entry or credit note. |
| `Due date cannot precede pledge date`, `Reminder days cannot be negative`, `Guardian is not linked to this student`, `Create a new pledge to change its parties or amount`, `Reminder logs are maintained by the scheduler`, `Pledges with payments or reminder logs cannot be deleted` | Fee Pledge rules. | Correct the value, or create a new pledge. |
| `Validity end cannot precede start`, `Pledge belongs to another student`, `Awards must start in Draft without allocations`, `Submitted award details are protected`, `Use Allocate to change award allocations`, `Use the Allocate Bursary button to choose a target and create a draft Payment Entry`, `Only unallocated Draft awards can be deleted` | Bursary Award rules. | Use **Allocate Bursary** and the workflow actions. |

See [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md), [Fee pledge](../reference/fee-pledge.md) and [Bursary award](../reference/bursary-award.md). If pledge reminders do not arrive, see [Scheduled jobs](scheduled-jobs.md) for the result texts the reminder job records.

## Electronic collections

| Symptom or message | Cause | Fix |
|---|---|---|
| The Daraja URL returns **Not permitted** | The `token` in the URL does not match the Ingress Token of an enabled Payment Channel with provider `M-Pesa Paybill` and the shortcode. | Copy the URL again from the Payment Channel. See [Payment channel](../reference/payment-channel.md). |
| The Daraja call returns result code 1 and `Rejected`. | The payload is invalid or incomplete. | Check the channel log and the Error Log entry `Paybill ingest failed: <code>`. |
| `Missing transaction code`, `Invalid transaction time`, `Transaction time is outside the accepted window` | The payload lacks `TransID`, or its time is more than 7 days old or more than 5 minutes ahead (East Africa Time). | Check the payload and the server clock. |
| `Only unapproved collections can be matched` | The collection is already approved or rejected. | Open a new collection or use the existing one. |
| `Match the student and invoice before approval`, `Only matched collections may be approved`, `Account reference must exactly match Student ID`, `Select exactly one Fees or Sales Invoice target` | The collection has not been matched properly. | Fill in the student and exactly one target, or fix the account reference. |
| `A rejection reason is required`, `Rejection reason is required`, `This collection cannot be rejected` | A rejection needs a reason, and only open collections can be rejected. | Enter a reason on an open collection. |
| `Collection already has a Payment Entry`, `Payment channel is disabled`, `Collection must be explicitly approved before posting`, `Payment differs from the approved collection`, `Payment references differ from the approved collection` | Posting rules. | Approve the collection from the form and let the app create the Payment Entry. |
| `Collections must enter as unmatched New inbox records`, `Original collection data is immutable`, `Payment linkage and approval audit are maintained by the approval action`, `Final collection records are protected`, `Posting is only allowed through approval`, `Collection inbox audit records cannot be deleted` | Collections are an audit trail. | Use the Match, Approve and Reject actions. |
| `Channel account must be an enabled school bank/cash account`, `Mode of Payment must be enabled with the channel account as its account for the school company`, `Another enabled channel already uses this provider and shortcode` | Payment Channel setup. | Correct the account, Mode of Payment or shortcode. |

See [Electronic collections](../workflows/electronic-collections.md).

## Library

| Message | Cause | Fix |
|---|---|---|
| `Use the library Issue, Return, Waive or Invoice action.` and `Use Issue Copy to issue a library copy.` and `Use the library Issue or Return action to change circulation status.` | The record was edited directly. | Use the action buttons. |
| `No library copy has this barcode.` | The barcode is wrong or the copy does not exist. | Check the barcode on the Library Copy. |
| `Borrower type must be Student or Employee.` and `The borrower must be an active Student or Employee.` | The borrower is not valid or is disabled. | Pick an active person. |
| `This copy is not available.` | The copy is on loan, lost or withdrawn. | Return it first, or choose another copy. |
| `The borrower has reached the loan limit.` | The Library Settings loan limit has been reached. | Return a book or raise the limit. |
| `This copy does not have one active loan to return.` | The copy is not on loan. | Check the copy status. |
| `A waiver reason of up to 1000 characters is required.` and `Only a pending, uninvoiced fine can be waived.` | Waive rules. | Enter a reason on a pending fine. |
| `Employee fines are record-only and cannot be invoiced.` | Only student fines can be invoiced. | Handle the employee fine outside the app. |
| `Only a pending fine on a returned loan can be invoiced.` | The loan is not returned or the fine is already settled. | Return the copy first. |
| `The student must have a linked Customer before invoicing.` | The Student has no Customer. | Link a Customer on the Student. |
| `Set the default currency in Education Settings (Finance tab) first.` | The school currency is empty. | Set it. |
| `Set a default Selling Price List in Selling Settings before invoicing fines.` | ERPNext has no default price list. | Set it in Selling Settings. |
| `Configure Company, Fee Account, Cost Center and the library Fine Item first.`, `The fine account and cost center must belong to the configured Company.`, `Use an enabled income account and a non-group cost center for fines.`, `The Fine Item must be an enabled, non-stock sales item.`, `The fine currency must match the configured school and Company currency.` | Fine invoice setup. | Correct [Library settings](../reference/library-settings.md) and the Finance tab. |
| `Fine per day must be a non-negative number.` and `{0} must be a positive whole number.` | A Library Settings value is invalid. | Enter a valid number. |
| `Circulation history cannot be deleted.`, `Circulation history cannot be renamed or merged.`, `A copy with circulation history cannot change its article or barcode.`, `A copy with circulation history cannot be deleted; mark it Withdrawn instead.` | History is protected. | Mark a copy **Withdrawn**. |
| `A barcode is required.` | The copy has no barcode. | Enter one. |

See [Library circulation](../workflows/library-circulation.md).

## Transport and meals

| Message | Cause | Fix |
|---|---|---|
| `Each fare needs a valid trip type and effective date.` and `Only one fare per trip type and effective date is allowed.` | Route fare table rules. | Correct the fare rows. |
| `No fare is effective for this trip type on the subscription start date.` | The route has no fare for that trip type on or before the start date. | Add a fare with an earlier effective date. |
| `Select a trip type and start date.` and `Route, trip type and start date are required.` | A needed value is missing. | Fill them in. |
| `{0} must be a finite non-negative amount.` and `{0} must be finite and between 0 and 999999999999.` | An amount is invalid. | Enter a normal positive number. |
| `Invalid discount type.`, `Select a discount type before entering a discount.`, `Discount cannot exceed 100 percent.`, `Discount cannot exceed the fare.`, `A reason is required for a discount.` | Discount rules. | Correct the discount. |
| `Only a Bursar or Head Teacher may change discount fields.` and `Discount approval is set by the server.` | Discounts need those roles. | Ask a Bursar or Head Teacher. |
| `Invoice linkage is set by the invoice action.` | The invoice link was edited by hand. | Use **Create Invoice**. |
| `An invoiced subscription cannot change its student, fare selection or discount.` and `The fare of an invoiced subscription cannot change. Keep its effective fare history.` | The subscription is already invoiced. | Create a new subscription. |
| `End date cannot be before start date.` | Dates are reversed. | Correct them. |
| `A full boarder cannot have an Active transport subscription.` | The student's boarder status is **Boarder**. | Change the status or the subscription. |
| `Subscription is required.`, `Route is required.` | The call has no subscription or route. | Pass the value. |
| `Configure {0} in Education Settings (Finance tab) before invoicing.` | The setting named in the message is empty. | Fill it. |
| `Transport income account must be an enabled ledger account in the configured company.`, `Transport cost center must belong to the configured company and cannot be a group.`, `Transport item must be an enabled non-stock sales item.`, `Transport currency must match the configured company's currency.` | Invoice setup. | Correct the Finance tab. |
| `The student must have a linked Customer before invoicing.` | The Student has no Customer. | Link one. |
| `Only an active subscription with a positive net fare can be invoiced.` | The status is not Active or the net fare is zero. | Fix the subscription. |
| `Legacy fare conflicts with the baseline for route {0}.` | The upgrade patch found a clash. See [Upgrades and patches](upgrades-and-patches.md). | Fix the route fares and migrate again. |
| The weekly alert in the Error Log lists vehicles with expired papers. | The compliance job found Active vehicles with expired or soon-to-expire insurance or inspection. | Renew the papers and update the dates on the [Transport vehicle](../reference/transport-vehicle.md). |

See [Transport](../workflows/transport.md) and [Meals and feeding](../workflows/meals-and-feeding.md).

## Students, curriculum and transitions

| Message | Cause | Fix |
|---|---|---|
| `A student cannot leave before joining on {0}.` | The transition date is before the joining date. | Correct the date. |
| `To CBC Level is required for {0}.` and `From CBC Level is required for {0}.` | The transition type needs that level. | Fill it in. |
| `Strand {0} is not in the level {1}.` and `Sub-strand {0} is not under the strand {1}.` | A Topic links to a strand or sub-strand that does not belong to the chosen level or strand. | Pick matching values. See [CBC curriculum setup](../workflows/cbc-curriculum-setup.md). |
| Strands, sub-strands or outcomes are missing. | The app ships none. | See [Fixtures and seed data](fixtures-and-seed-data.md). |

See [Student transitions](../workflows/student-transitions.md).

## Pathways

| Message | Cause | Fix |
|---|---|---|
| `Set the Current Academic Year in Education Settings first.` | No current academic year. | Set it. |
| `Confirm the draft track label with the school before enabling this combination.` and `The combination must use a confirmed track in its pathway.` | The track is unconfirmed (new installs create tracks unconfirmed). | Confirm the track on the [CBC pathway](../reference/cbc-pathway.md). |
| `Track labels must be non-empty and unique within a pathway.` | Track table rule. | Correct labels. |
| `Update combinations using a track before renaming, removing or unconfirming it.` | A combination still uses the track. | Change the combinations first. |
| `Capacity cannot be negative.` and `Capacity cannot be reduced below an existing year's placed count.` | Capacity rules. | Enter a valid capacity. |
| `Select a track belonging to this pathway.`, `A combination needs distinct subjects with a course on every row.`, `Every combination subject must be Core or Elective.` | Combination rules. See [CBC subject combination](../reference/cbc-subject-combination.md). | Correct the rows. |
| `A submitted choice uses this combination. Create a new combination to change its subjects or track.` | A learner has chosen it. | Create a new combination. |
| `The selected subject combination is not available.` | The combination is disabled or missing. | Enable it or choose another. |
| `Only one active pathway choice is allowed per student and academic year.`, `First and second choices must be different combinations.`, `A first-choice combination is required.`, `New or draft choices must use the current academic year.`, `Student and academic year cannot be changed.` | Choice rules. | Edit the existing choice. |
| `A linked guardian's active Data Sharing consent is required before submission or placement.` | No guardian has active **Data Sharing** consent. | Record consent. See [Parent portal and consent](../workflows/parent-portal-and-consent.md). |
| `Your pathway choice has already been submitted and is read-only.`, `Student choices cannot be changed after submission.`, `A placed choice is the authoritative placement and cannot be edited.`, `Only the student or a linked guardian may edit or submit this choice.`, `This student is not linked to your account.` | The choice is locked or belongs to someone else. | Ask a reviewer to return it. |
| `Select a placement combination first.`, `This placement requires a Head Teacher override with a reason.`, `Head Teacher override placement requires a reason.`, `Only the Head Teacher may override placement.`, `Only reviewers may prepare placement details after review.` | Placement rules. | Select a combination or ask the Head Teacher. |
| `You cannot perform this pathway workflow transition.`, `KJSEA basis is protected.`, `Approval and placement audit fields are server managed.` | Role or server-managed field rules. | Use the correct role. |

See [Pathway choice and placement](../workflows/pathway-choice-and-placement.md).

## Teaching, exams and timetable

### Teaching and exams

| Message | Cause | Fix |
|---|---|---|
| `Select an approved scheme for the same Instructor and Course.`, `Select a week belonging to the approved Scheme of Work.`, `Select an approved Scheme of Work.` | The lesson plan needs an approved scheme. | Approve the scheme first. |
| `Scheme weeks must have distinct positive week numbers.` | Week numbers repeat or are zero. | Correct them. |
| `You may only prepare documents for your linked Instructor.`, `Only an academic administrator may change the Instructor.` | Instructor ownership. | Use your own instructor record. |
| `New teaching documents must start in Draft.`, `Return the document to Draft before changing its content.`, `This document is read-only; use a Workflow action.`, `Only Draft teaching documents may be deleted.` | Workflow rules. | Use the workflow actions. |
| `Released examination papers are immutable.`, `A locked paper can only be released at or after its release time.`, `Set a release time before approving an examination paper.`, `The examination release time has not been reached.` | Exam release rules. | Set **Release On** before approving; wait for the time. |
| `Duration must be greater than zero.`, `Add at least one examination question.`, `Each question must occur once and have positive marks.` | Paper contents. | Correct the paper. |
| `A question used by an approved, locked or released paper is immutable.`, `This question belongs to a confidential examination.`, `You cannot use another instructor's confidential examination question.`, `This quiz contains confidential examination questions.` | Exam confidentiality. | Create a copy of the question. |
| `Exam question resources must be private File attachments to that Question.`, `Make all Question attachments private before using the question in an examination.`, `All examination question attachments must be private local files.`, `An examination question attachment has a public copy; replace that resource.`, `Examination attachments cannot be detached or reassigned.`, `Attachments to approved, locked or released examinations are immutable.`, `This attachment has a public copy; upload different confidential content.`, `Upload examination attachments as private local files, not public files or URLs.`, `This examination attachment is confidential.` | Exam file rules. | Upload private files. |
| `Only locked or released examination papers may be printed.` | The paper is not locked or released. | Print after locking. |
| An Instructor sees `Not allowed via controller permission check` or `Not a valid Workflow Action`. | The workflow or permission rule stops the action before the app's own message. | Check the paper state and your role. See [Scheme, lesson and exam planning](../workflows/scheme-lesson-and-exam-planning.md). |
| A Locked paper stays Locked after its release time. | The hourly job has not run or failed. | See [Scheduled jobs](scheduled-jobs.md) and the Error Log title `Exam Paper release failed`. |

### Timetable

| Message | Cause | Fix |
|---|---|---|
| `Select a valid day and an end time after the start time` | Period times. | Correct them. |
| A second period on the same day and start time shows `Day must be unique`. | A unique index on day and start time. | Use a different start time. |
| `Lesson counts and daily limits must be positive integers`, `A disabled Student Group cannot be scheduled`, `Course must match the course-based Student Group` | Requirement rules. | Correct the requirement. |
| `Availability day must match its period`, `You may only change your own instructor availability` | Availability rules. | Edit your own rows. |
| `Maximum backtracks must be a nonnegative integer` | Search limit. | Enter 0 or more. |
| `Use Generate or Publish to change a timetable run`, `New timetable runs must be empty drafts`, `Published timetable runs cannot be deleted` | Run rules. | Use the buttons. |
| `Published runs cannot be regenerated; create a new run` | The run is published. | Create a new run. |
| `No timetable requirements exist for this term's student groups` | No requirements. | Add requirements. |
| `Scheduling inputs changed; regenerate this run before publishing` (and the related `Timetable constraints changed...`, `Lesson requirements changed...`, `Student Group course changed...`, `The run's term changed; reload and try again`) | Inputs changed after generation. | Generate again. |
| `Generate the timetable before publishing`, `Resolve all unplaced lessons before publishing`, `An empty timetable cannot be published` | Not ready. | Generate, then fix the conflicts. |
| `Academic Term requires a valid start and end date` and `The term has no date for one or more weekly slots; regenerate with matching periods` | Term dates. | Set the dates. |
| `Cannot replace linked Course Schedules: {0}` | A Course Schedule from an earlier publish is used by attendance or assessments. | Remove those links first. |
| `Published timetable schedules can only be replaced by Publish` | Course Schedule was edited directly. | Publish again. |
| Status **Failed** with a Generation Error. | Generation raised an error; see Error Log `Timetable generation failed`. | Fix and generate again. |
| Publishing takes a long time. | Publishing creates one Course Schedule per slot per week. | Allow it time. See [Timetable generation](../workflows/timetable-generation.md). |

## Messages, portal and consent

| Message | Cause | Fix |
|---|---|---|
| `Audience filters must be a JSON object.`, `Class requires a student_group string.`, `Student group does not exist.`, `Fees Balance requires minimum_balance and optional company.`, `Minimum balance must be a positive number.`, `Invalid company.`, `Guardian List requires a non-empty guardians list.`, `Choose between 1 and 1000 guardian IDs.`, `An audience guardian does not exist.`, `Invalid audience.` | The audience filter is not valid. | Correct the filter. See [Scheduled message](../reference/scheduled-message.md). |
| `Message body is required.`, `Scheduled and dispatched messages cannot be edited.`, `Use Schedule to build the recipient list.`, `Scheduled and dispatched messages cannot be deleted.` | Message rules. | Edit a Draft only. |
| `Only draft messages with a future send time can be scheduled.` | Not a draft or the time has passed. | Set a future **Send At**. |
| `No linked guardians match the audience.` | The audience is empty. | Widen it. |
| Messages stay **Scheduled** after **Send At**. | **Enable Scheduled Messages** is off, or the scheduler or worker is not running. | See [Scheduled jobs](scheduled-jobs.md). |
| Recipients show `Skipped: no active consent` or `Skipped: no mobile number`. | No Messaging consent or number. | Record consent; add a number. |
| `Consent history cannot be edited. Create a new consent decision.`, `Consent history cannot be deleted. Record a revoked decision instead.`, `Invalid consent decision.` | Consent is an audit trail. | Add a new decision. |
| `Guardian is not linked to this student.`, `You may only record consent for your linked children.`, `Guardians must record consent through the portal.`, `Only a linked guardian can record consent.` | Only the linked guardian can record it, in the portal. | Ask the guardian to sign in. |
| `USSD consent is unavailable until an aggregator is configured.` | The USSD channel is not supported. | Use another channel. |
| `Please sign in to access your child's records.` and `You are not linked to this student.` | Not signed in, or the account is not a guardian or student of that child. | Link the Guardian or Student user. |
| `Invalid page size.` and `Page size must be between 1 and 100; start cannot be negative.` | A portal API call has bad paging. | Use limit 1 to 100. |
| `Only this student's draft choice can be submitted.` | Not the draft owner. | Use the owner's account. |
| `Invalid section.`, `Choose grant or revoke.`, `Invalid action.` | A bad request to the `/guardian` page. | Reload and use the page controls. |
| `Login records are written only by the authenticated session hook.` and `Login audit records cannot be deleted.` | Parent Login Log is system-written. | None needed. |

See [Parent portal and consent](../workflows/parent-portal-and-consent.md) and [Scheduled messages](../workflows/scheduled-messages.md).

## Reports

| Message | Cause | Fix |
|---|---|---|
| `Invalid student filter`, `Invalid timetable filter`, `Invalid borrower type.`, `Invalid borrower.`, `Invalid coverage filter.`, `Invalid consent purpose.`, `Invalid consent status.` | A report filter holds a value the report does not accept. | Pick a value from the filter list. |
| `Report filters must be names, not filter expressions.` | A filter was entered as a list or expression. | Enter a plain name. |

See the pages under [Reports](../reports/pledge-status.md).

## Related pages

- [Scheduled jobs](scheduled-jobs.md)
- [Fixtures and seed data](fixtures-and-seed-data.md)
- [Upgrades and patches](upgrades-and-patches.md)
- [Hooks and events](../developer/hooks-and-events.md)
