---
title: Student Meal Subscription
order: 160
---

A **Student Meal Subscription** enrols one learner in a [Meal Programme](meal-programme.md) for a term. It records which meals the learner receives, any dietary needs or allergies, the fee taken from the programme and how that fee is being met. The process is described in [Meals and feeding](../workflows/meals-and-feeding.md).

![Student Meal Subscription for a boarder on the full-board programme](../images/student-meal-subscription-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Student | `student` | Link → Student | Yes | The learner. Shown in the list. |
| Student Name | `student_name` | Data | | Read-only, copied from the student. |
| Meal Programme | `meal_programme` | Link → [Meal Programme](meal-programme.md) | Yes | The programme. Shown in the list. Choosing it fills **Subscription Fee**. |
| Academic Term | `academic_term` | Link → Academic Term | Yes | The term the subscription covers. |
| Included Meals | `included_meals` | Table MultiSelect → Meal Type Item | Yes | The meals the learner receives, chosen from the [Meal Types](meal-programme.md#meal-type). |
| Dietary Requirements / Allergies | `dietary_notes` | Text | | For example `No peanuts.` The kitchen can read it from the record. |
| Subscription Fee | `subscription_fee` | Currency | | Read-only. Copied from the programme's **Cost Per Student Per Term** when the programme is selected. |
| Payment Status | `payment_status` | Select | Yes | `Unpaid`, `Partially Paid`, `Paid`, `Government Sponsored` or `Waived`. Set by hand. Shown in the list. |
| Sales Invoice | `sales_invoice` | Link → Sales Invoice | | Read-only. Not filled in by the app: no invoice action exists for meals. |
| Government Sponsored (NSNP) | `government_sponsored` | Check | | Default off. Tick it for learners whose meals are funded by the National School Meals Programme. |
| Start Date | `start_date` | Date | Yes | First day of the subscription. |
| End Date | `end_date` | Date | | Optional. |
| Status | `subscription_status` | Select | Yes | `Active`, `Suspended`, `Cancelled` or `Expired`. Set by hand. Shown in the list. |

![Student Meal Subscription list](../images/meals-and-feeding-04-subscriptions-list.png)

## Naming

- Name: `MEAL-SUB-{YYYY}-{#####}`, for example `MEAL-SUB-2026-00052`. Not submittable; track changes is on. The only child table is the **Meal Type Item** multi-select (see [Meal Programme](meal-programme.md#meal-type)).
- Linked from: the Student form's **Kenya → Meal Subscription** button, which opens this list filtered to the student (shown when **Enable Meals** is on in [Education Settings](../getting-started/education-settings.md)).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Catering Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Bursar | Yes | Yes | Yes | | report, export, print, email, share |

Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The subscription has no save-time checks beyond the required fields:

- **Subscription Fee** is the programme's term cost at the time the programme was chosen. Changing the programme again refreshes it. A programme with a term cost of 21,000, such as `Boarding Full Board`, gives 21,000; the sample `NSNP Lunch Programme` gives 3,000.
- **Payment Status** and **Status** are not changed by the app. Set **Payment Status** to `Government Sponsored` yourself when you tick **Government Sponsored (NSNP)**, as in the sample subscription for `NSNP Lunch Programme`.
- **Included Meals** are not compared with the meal types of the programme; choose the meals the programme serves.
- The same student can hold more than one subscription, and the dates are not compared.
- The subscription has no invoice button. Raise the term invoice from **Accounts → Sales Invoice**, as described in [Meals and feeding](../workflows/meals-and-feeding.md#bill-the-meal-fee), and follow payment from there; the **Sales Invoice** field is not filled in by the app.

## Related pages

- [Meals and feeding](../workflows/meals-and-feeding.md)
- [Meal Programme](meal-programme.md)
- [Daily Meal Record](daily-meal-record.md)
