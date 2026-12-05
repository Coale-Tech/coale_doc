---
title: Meal Programme
order: 150
---

A **Meal Programme** describes one feeding arrangement: who funds it, how many meals a day it serves, which meals those are, who provides them and what a term costs per learner. [Student Meal Subscriptions](student-meal-subscription.md) enrol learners in a programme and take their fee from it, and [Daily Meal Records](daily-meal-record.md) can name the programme a meal was served under. The process is described in [Meals and feeding](../workflows/meals-and-feeding.md).

![Meal Programme form for the government-funded lunch programme](../images/meal-programme-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Programme Name | `programme_name` | Data | Yes | Unique. It becomes the name of the record (for example `Boarding Full Board`) and is what subscriptions and daily records store. Shown in the list. |
| Programme Type | `programme_type` | Select | Yes | `Government Funded (NSNP)`, `Parent Funded`, `Mixed Funding`, `External Provider`, `Faith-Based Sponsored` or `NGO Sponsored`. Shown in the list. |
| Status | `programme_status` | Select | Yes | `Active`, `Inactive`, `Pilot` or `Suspended`. Shown in the list. |
| Meals Per Day | `meals_per_day` | Int | Yes | How many meals the programme serves each school day. |
| Meal Types | `meal_types` | Table MultiSelect → Meal Type Item | Yes | The meals served, chosen from the [Meal Type](#meal-type) records. |
| Dietary Category | `dietary_category` | Select | | `Regular`, `Special Diet`, `Medical`, `Religious (Halal)`, `Religious (Kosher)`, `Vegetarian` or `Vegan`. |
| Provider Name | `provider_name` | Data | | Provider Information section. The caterer or supplier. |
| Provider Contact | `provider_contact` | Data | | Phone or email of the provider. |
| Provider Contract | `provider_contract` | Attach | | The signed contract. |
| Cost Per Student Per Term | `term_cost` | Currency | | The term fee for one learner. It is copied into **Subscription Fee** on each subscription. |
| Government Contribution | `government_contribution` | Currency | | The part of the term cost paid by the government (for example under the National School Meals Programme). Informational. |
| Parent Contribution | `parent_contribution` | Currency | | Read-only. Not calculated by the form. The sample site shows 21,000 for `Boarding Full Board` and 0 for `NSNP Lunch Programme`. |
| Nutritional Targets (calories, protein, etc.) | `nutritional_targets` | Text | | Nutritional Information section. |
| Special Dietary Provisions | `special_dietary_provisions` | Text | | For example vegetarian options. |

![Meal Programme list](../images/meals-and-feeding-01-programmes-list.png)

### Meal Type

A **Meal Type** is a master record that names one kind of meal. The five standard ones, created when the app is installed, are `Breakfast`, `Mid-Morning Snack`, `Lunch`, `Evening Tea` and `Dinner`. Add others from **Education → Kenya Meals & Feeding → Meal Programme** by opening the **Meal Types** field and choosing **Create a new Meal Type**, or from the Meal Type list.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Meal Type Name | `meal_type_name` | Data | Yes | Unique. It becomes the name of the record. |

![Meal Type list with the five standard meals](../images/meals-and-feeding-02-meal-types-list.png)

Roles: **System Manager** read, write, create, delete; **Catering Manager** read, write, create; **Academic Admin** read; **Bursar** select (can pick a meal type in a link field). Meal Types are not submittable, and track changes is on.

### Meal Type Item (child table)

The **Meal Types** field of a programme and the **Included Meals** field of a [Student Meal Subscription](student-meal-subscription.md) are multi-select tables. Each row of the child table **Meal Type Item** has one field, **Meal Type** (`meal_type`, Link → Meal Type, required). The form shows the selected meals as tags.

The **Meal Type** select on a Daily Meal Record is a fixed list of the same five names and is not read from the Meal Type records.

## Naming and linked DocTypes

- Name: the value of **Programme Name** (naming by field). Not submittable; track changes is on.
- Linked from: [Student Meal Subscription](student-meal-subscription.md) (**Meal Programme**), [Daily Meal Record](daily-meal-record.md) (**Meal Programme**), and the **Enrolled in Meal Programme** check on the Student form (see [Custom fields](custom-fields.md)).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Catering Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Academic Admin | Yes | | | | |
| Bursar | Yes | | | | |
| Kitchen Staff | | | | | select |

Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The programme has no save-time checks: it validates only the required fields. **Meals Per Day** is not compared with the number of **Meal Types** selected, **Government Contribution** is not compared with **Cost Per Student Per Term**, and **Parent Contribution** is not filled in. Enter the three cost fields consistently; a programme paid entirely by the state has a term cost equal to the government contribution, as in the sample `NSNP Lunch Programme` (3,000 and 3,000).

## Related pages

- [Meals and feeding](../workflows/meals-and-feeding.md)
- [Student Meal Subscription](student-meal-subscription.md)
- [Daily Meal Record](daily-meal-record.md)
