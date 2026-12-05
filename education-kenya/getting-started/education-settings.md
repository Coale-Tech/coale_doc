---
title: Education Settings
order: 20
---

Education Kenya does not have a settings page of its own. It adds four tabs (**School**, **Students**, **Finance**, **Communications**) to the standard **Education Settings** page as Custom Fields whose fieldnames start with `kenya_`. Open it from **Education** > **Education Settings**, or go to `/desk/education/education-settings`. The tabs are created on install and re-created on every migrate; see [Custom fields](../reference/custom-fields.md).

Settings are read by code with the `kenya_` prefix removed. The tables below say, for each setting, whether any part of the app acts on it. A setting marked "Stored only" is saved and shown on the page, but nothing in the app reads it; use it as a school record (or read it in your own reports and scripts).

## Who can change it

| Role | Access |
|---|---|
| System Manager, Education Manager | Edit. Education Manager also gets the select permission on the Account, Company, Cost Center, Currency, Item, Kenya County, Kenya Sub County, Meal Programme and Mode of Payment lists that the page links to. |
| Head Teacher, Academic Admin | Read only (the app adds a read permission for both roles). |

See [Roles and permissions](roles-and-permissions.md).

## School tab

![School tab](../images/education-settings-01-school.png)

| Label | Fieldname | Type | Default | Used by the app |
|---|---|---|---|---|
| School Name | `kenya_school_name` | Data | `Your School Name` on first install | Stored only. |
| School Code | `kenya_school_code` | Data | `SCH001` on first install | Stored only. |
| School Type | `kenya_school_type` | Select | `Public (Day)` on first install | Stored only. Options: Public (Day), Public (Boarding), Public (Mixed Day & Boarding), Private (Day), Private (Boarding), Private (Mixed), Faith-Based, International, Special Needs School. |
| County | `kenya_county` | Link to [Kenya County](../reference/kenya-county.md) | | Stored only. |
| Sub-County | `kenya_sub_county` | Link to Kenya Sub County | | Stored only. |
| Ward | `kenya_ward` | Data | | Stored only. |
| MoE Registration Number | `kenya_moe_registration_number` | Data | | Stored only. |
| NEMIS School Code | `kenya_nemis_school_code` | Data | | Stored only. |
| TSC Code | `kenya_tsc_code` | Data | | Stored only. |
| School Email | `kenya_school_email` | Data | | Stored only. |
| School Phone | `kenya_school_phone` | Data | | Stored only. |
| Enable CBC Assessments | `kenya_enable_cbc_assessments` | Check | 1 | Stored only. PL1 to PL4 mapping runs whether or not this is ticked. |
| Enable Transport Module | `kenya_enable_transport` | Check | 0 | Adds the **Transport Subscription** button to the Student form (Kenya group). The Transport DocTypes work without it. |
| Enable Meals Module | `kenya_enable_meals` | Check | 0 | Adds the **Meal Subscription** button to the Student form. The Meals DocTypes work without it. |
| Enable MoE Compliance | `kenya_enable_moe_compliance` | Check | 0 | Stored only. The MoE scheduled jobs run regardless. |

## Students tab

![Students tab](../images/education-settings-02-students.png)

| Label | Fieldname | Type | Default | Used by the app |
|---|---|---|---|---|
| Require UPIN (Unique Personal Identifier) | `kenya_require_upin` | Check | 1 | When a Student is saved without a UPIN, an orange alert says `UPIN (Unique Personal Identifier) is recommended for {student} per Kenya MoE requirements.` The save is not blocked. The weekly job [Scheduled jobs](../administration/scheduled-jobs.md) also lists students with no UPIN. |
| Require NEMIS Number | `kenya_require_nemis_number` | Check | 1 | The same alert and weekly check for the NEMIS number. |
| Require Birth Certificate Number | `kenya_require_birth_certificate` | Check | 0 | Stored only. |
| Auto-Generate Student ID | `kenya_auto_generate_student_id` | Check | 1 | Stored only. |
| Student ID Format | `kenya_student_id_format` | Data | | Stored only. The field help reads `e.g., SCH-{YYYY}-{#####}`. |
| Auto-Assign CBC Level from Program | `kenya_auto_assign_cbc_level` | Check | 1 | Stored only. The Student form fills the CBC Level from the Program's own **CBC Level** field whenever you pick a Program. |
| Program to CBC Level Mapping | `kenya_default_cbc_level_by_program` | Table ([CBC Program Level Mapping](../reference/custom-fields.md)) | | Stored only. The mapping the app uses is the CBC Level field on the Program (see [CBC curriculum setup](../workflows/cbc-curriculum-setup.md)). |
| Track Special Needs | `kenya_track_special_needs` | Check | 1 | Stored only. |
| Special Needs Categories | `kenya_special_needs_categories` | Table (CBC Special Needs Category) | | Stored only. |
| Track Boarding Status | `kenya_track_boarding_status` | Check | 1 | Stored only. |
| Boarding Types | `kenya_boarding_types` | Table (CBC Boarding Type) | | Stored only. |
| Track Transport for Students | `kenya_track_transport` | Check | 0 | Stored only. |
| Transport Mandatory for Boarders | `kenya_transport_mandatory_for_boarders` | Check | 0 | Stored only. The rule that a full boarder cannot hold an Active transport subscription is always enforced; see [Transport](../workflows/transport.md). |
| Track Meal Programme for Students | `kenya_track_meal_programme` | Check | 0 | Stored only. |
| Default Meal Programme | `kenya_default_meal_programme` | Link to [Meal Programme](../reference/meal-programme.md) | | Stored only. |


## Finance tab

![Finance tab](../images/education-settings-03-finance.png)

| Label | Fieldname | Type | Default | Used by the app |
|---|---|---|---|---|
| Default Currency | `kenya_default_currency` | Link to Currency | `KES` on first install | Must equal the Company's default currency when you invoice transport, allocate bursaries, match collections or invoice library fines. |
| Default Fee Account | `kenya_default_fee_account` | Link to Account | | Income account on the library fine invoice. |
| Default Transport Account | `kenya_default_transport_account` | Link to Account | | Income account on the transport invoice. Must be an enabled ledger (non-group) Income account of the Company. |
| Default Meals Account | `kenya_default_meals_account` | Link to Account | | Stored only. |
| Company | `kenya_company` | Link to Company | | Company on transport and library fine invoices, bursary payments, collections and [Payment Channel](../reference/payment-channel.md). |
| Cost Center | `kenya_cost_center` | Link to Cost Center | | Cost center on transport and library fine invoices and bursary payments. Must belong to the Company and not be a group. |
| Default Payment Account | `kenya_default_payment_account` | Link to Account | | Bank or cash account used when a bursary is allocated to a student's invoice. |
| Default Mode of Payment | `kenya_default_payment_mode` | Link to Mode of Payment | | Mode of payment on that payment entry. |
| Transport Invoice Item | `kenya_transport_item` | Link to Item | | Item on the transport invoice. Must be an enabled, non-stock sales item. |

Messages you can meet when a Finance setting is missing or wrong:

| Message | Raised by |
|---|---|
| `Configure {fieldname} in Education Settings (Finance tab) before invoicing.` (fieldname is `company`, `cost_center`, `transport_item`, `default_transport_account` or `default_currency`) | Transport invoice |
| `Configure company, currency, payment account, payment mode and cost center in Education Settings (Finance tab)` | Bursary allocation |
| `Configure Company, Fee Account, Cost Center and the library Fine Item first.` | Library fine invoice |

## Communications tab

![Communications tab](../images/education-settings-04-communications.png)

| Label | Fieldname | Type | Default | Used by the app |
|---|---|---|---|---|
| Pledge Reminder Days Before Due | `kenya_pledge_reminder_days` | Int | 3 | Default for the **Reminder Days Before Due** field of a new [Fee Pledge](../reference/fee-pledge.md) when that field is left empty. Existing pledges keep their own value. |
| Enable Pledge Reminders | `kenya_enable_pledge_reminders` | Check | 0 | Switch for the daily pledge reminder job. See [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md). |
| Enable Scheduled Messages | `kenya_enable_scheduled_messages` | Check | 0 | Lets the five-minute dispatcher send due [Scheduled Message](../reference/scheduled-message.md) records, and must also be ticked before pledge reminders are sent. See [Scheduled messages](../workflows/scheduled-messages.md). |

## Related pages

- [Quick start](quick-start.md)
- [Custom fields](../reference/custom-fields.md)
- [Data fixtures and seed data](../administration/fixtures-and-seed-data.md)
