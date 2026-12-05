---
title: Daily Meal Record
order: 155
---

A **Daily Meal Record** is the kitchen's log for one meal: what was served, how many learners were fed, how much food was prepared and wasted, what it cost, and whether quality, diet and hygiene standards were met. Kitchen staff fill it in after each service. The process is described in [Meals and feeding](../workflows/meals-and-feeding.md).

![Daily Meal Record for a school lunch](../images/daily-meal-record-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Date | `record_date` | Date | Yes | The date of the meal. Shown in the list. |
| Meal Type | `meal_type` | Select | Yes | `Breakfast`, `Mid-Morning Snack`, `Lunch`, `Evening Tea` or `Dinner`. Part of the record name. Shown in the list. |
| Meal Programme | `meal_programme` | Link → [Meal Programme](meal-programme.md) | | The programme the meal was served under. Shown in the list. |
| Menu Description (what was served) | `menu_description` | Text | | For example `Githeri with cabbage`. |
| Recorded By | `recorded_by` | Link → User | Yes | The person who filled in the record. |
| Students Served | `students_served` | Int | Yes | Number of learners fed. Shown in the list. |
| Meals Prepared | `meals_prepared` | Int | Yes | Portions cooked. |
| Meals Wasted | `meals_wasted` | Int | | Portions not eaten. |
| Cost Per Serving | `cost_per_serving` | Currency | | Cost of one portion. |
| Total Cost | `total_cost` | Currency | | Read-only. Students Served × Cost Per Serving. |
| Dietary Requirements Met | `dietary_compliance` | Check | | Default on. Untick when a learner's dietary need was not met. |
| Food Quality Rating | `food_quality_rating` | Select | | `Excellent`, `Good`, `Fair` or `Poor`. |
| Hygiene Standards Met | `hygiene_compliance` | Check | | Default on. |
| Kitchen Staff Present | `staff_present` | Int | | Number of kitchen staff on duty. |
| Incidents / Notes | `incidents_notes` | Text Editor | | Anything the school should remember about the service. |
| Attachments (photos, receipts) | `attachments` | Attach | | One file. |

The form groups the fields into **Quantities & Costs**, **Quality & Compliance** and **Notes & Attachments**.

![Daily Meal Record list](../images/meals-and-feeding-03-daily-records-list.png)

## Naming

- Name: `MEAL-{YYYY-MM-DD}-<Meal Type>`, for example `MEAL-{YYYY-MM-DD}-Lunch`. The name is made from the **Meal Type** only, so each Meal Type has one record. To log a later meal of the same type, open that record and update the date and quantities; **Track Changes** keeps the earlier values in the form's version history. Saving a second new record for a Meal Type that already has one shows Frappe's duplicate-entry message, which names the existing record.
- Not submittable; track changes is on. No child tables.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Catering Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Kitchen Staff | Yes | Yes | Yes | | report, export, print, email, share |

A record-level rule (`has_meals_permission` in `permissions.py`) also applies: **System Manager**, **Head Teacher** and **Catering Manager** pass it, and so does the role `Kenya System Administrator` if you create it. **Kitchen Staff** appears in the table above and sees the list of records; opening or creating an individual record is governed by the record-level rule, so give the kitchen team the **Catering Manager** role for day-to-day entry. Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- The record has no save-time validation. Students Served, Meals Prepared and Meals Wasted are not compared with each other.
- **Total Cost** is calculated in the form: whenever **Students Served** or **Cost Per Serving** changes, the form sets Total Cost to their product. For the sample lunch, 412 learners at 45.00 gives 18,540.00. A record created by data import or through the API keeps whatever Total Cost it is given, so supply the value in those cases.
- **Dietary Requirements Met** and **Hygiene Standards Met** are plain check boxes for reporting; nothing is triggered when they are cleared.

## Related pages

- [Meals and feeding](../workflows/meals-and-feeding.md)
- [Meal Programme](meal-programme.md)
- [Student Meal Subscription](student-meal-subscription.md)
