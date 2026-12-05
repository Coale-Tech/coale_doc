---
title: Meals and feeding
order: 70
---

This workflow covers school feeding: defining the meal programmes, enrolling learners with their dietary needs, logging what the kitchen served each day, and billing the meal fee. The Catering Manager runs the programmes and the daily records, the kitchen team records each service, and the Bursar enrols learners and bills the fee.

## Goal

Every learner on a feeding arrangement has a subscription that shows the programme, the meals and any allergies, the kitchen keeps a record of each meal, and the term fee reaches Accounts as an invoice.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Catering Manager** for programmes and daily records, **Kitchen Staff** for daily entries, **Bursar** for subscriptions. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Switch | **Enable Meals Module** is ticked on the **School** tab of [Education Settings](../getting-started/education-settings.md). The **Kenya → Meal Subscription** button on a Student only shows while it is on. |
| Meal types | The five standard [Meal Types](../reference/meal-programme.md#meal-type) (`Breakfast`, `Mid-Morning Snack`, `Lunch`, `Evening Tea`, `Dinner`) are installed with the app. |
| Students | An enabled **Student**, and, to bill the fee, a linked **Customer**. |
| Academic Term | The term the subscription covers. |

## Steps

### 1. Switch meals on

Open **Education → Education Settings**, tick **Enable Meals Module** on the **School** tab and save.

![School tab of Education Settings with the module switches](../images/education-settings-01-school.png)

### 2. Create the meal programmes

1. Open **Education → Kenya Meals & Feeding → Meal Programme** and choose **Add Meal Programme**.
2. Enter the **Programme Name**, **Programme Type**, **Status** and **Meals Per Day**, and choose the **Meal Types** the programme serves.
3. Under **Provider Information** enter the provider and contact, the **Cost Per Student Per Term** and the **Government Contribution**. For a programme paid for by the National School Meals Programme the two amounts are equal.
4. Under **Nutritional Information** record the targets and any special dietary provisions. Save.

![Meal Programme list](../images/meals-and-feeding-01-programmes-list.png)

To use a meal that is not in the standard list, create it first from the **Meal Type** list.

![Meal Type list](../images/meals-and-feeding-02-meal-types-list.png)

Field by field: [Meal Programme](../reference/meal-programme.md).

### 3. Enrol a learner

1. Open the Student and press **Kenya → Meal Subscription**, then **Add Student Meal Subscription**. Or open **Education → Kenya Meals & Feeding → Student Meal Subscription**.
2. Choose the **Student**, the **Meal Programme** and the **Academic Term**. **Subscription Fee** is filled in from the programme's term cost.
3. Choose the **Included Meals**, enter **Dietary Requirements / Allergies** if there are any, and set **Start Date**.
4. For learners funded by the National School Meals Programme tick **Government Sponsored (NSNP)** and set **Payment Status** to `Government Sponsored`. Otherwise leave it `Unpaid`.
5. Set **Status** to `Active` and save. The name is `MEAL-SUB-<year>-<number>`.

![Student Meal Subscription list](../images/meals-and-feeding-04-subscriptions-list.png)

On the Student form, the **Transport & Meals** section also holds **Enrolled in Meal Programme** and **Dietary Requirements**, which you can use to show the learner's status at a glance. They are separate from the subscription. Field by field: [Student Meal Subscription](../reference/student-meal-subscription.md).

### 4. Log each meal

1. Open **Education → Kenya Meals & Feeding → Daily Meal Record** and choose **Add Daily Meal Record**.
2. Enter the **Date**, **Meal Type**, **Meal Programme**, the **Menu Description** and **Recorded By**.
3. Under **Quantities & Costs** enter **Students Served**, **Meals Prepared**, **Meals Wasted** and **Cost Per Serving**. **Total Cost** appears as soon as you enter the students served and cost per serving: 96 learners at 55.00 gives 5,280.00.
4. Under **Quality & Compliance** set the **Food Quality Rating**, the **Hygiene Standards Met** and **Dietary Requirements Met** boxes and **Kitchen Staff Present**. Record anything unusual in **Incidents / Notes** and attach photos or receipts.
5. Save.

![Daily Meal Record list](../images/meals-and-feeding-03-daily-records-list.png)

A record is named `MEAL-{YYYY-MM-DD}-<Meal Type>`, so there is one record for each Meal Type. To log the next service of the same type, open its record, update the date and quantities, and save; the earlier values stay in the version history under the form's **Activity** section. Field by field: [Daily Meal Record](../reference/daily-meal-record.md).

### Bill the meal fee

The subscription has no invoice button. When the term begins, the Bursar creates the invoice in Accounts:

1. Open **Accounts → Sales Invoice** and choose **Add Sales Invoice**.
2. Choose the student's **Customer**, add the item your school uses for meal fees, and enter the subscription's **Subscription Fee** as the rate.
3. Save and submit the invoice, and take payment as for any other invoice.
4. Return to the subscription and set **Payment Status** to `Partially Paid` or `Paid` as payments arrive, or `Waived`.

For learners with **Government Sponsored (NSNP)** ticked, no parent invoice is raised; the subscription keeps the `Government Sponsored` status. The **Default Meals Account** on the Finance tab of Education Settings is a stored school record and is not used when an invoice is created. See [Fees and billing](fees-and-billing.md) for the rest of the billing process.

## What happens in the background

- Choosing a programme on a subscription copies its **Cost Per Student Per Term** into **Subscription Fee**.
- The Daily Meal Record form multiplies **Students Served** by **Cost Per Serving** to fill **Total Cost** whenever either value changes.
- No scheduled job touches meals. The programmes, subscriptions and records are plain records that you can filter, export or chart.

## How to verify

- The programme list shows each programme with its type and status.
- A subscription shows the fee of its programme and the meals chosen.
- The Daily Meal Record list shows the date, meal, programme and the number of learners served for each record.
- **Total Cost** equals students served times cost per serving.

## Common errors and fixes

| Message or symptom | Cause and fix |
|---|---|
| A duplicate-entry message naming `MEAL-{YYYY-MM-DD}-<Meal Type>` when saving a new Daily Meal Record. | A record for that Meal Type already exists. Open it and update the date and quantities instead of creating a new one. |
| A permission message when a kitchen user opens or adds a Daily Meal Record. | Individual records are limited to **System Manager**, **Head Teacher** and **Catering Manager**. Give the user the **Catering Manager** role. See [Daily Meal Record](../reference/daily-meal-record.md#permissions). |
| **Meal Types** or **Included Meals** is empty when you save. | Both are required. Pick at least one meal from the list. |
| **Subscription Fee** shows 0. | The programme has no **Cost Per Student Per Term**. Set it on the programme and choose the programme again on the subscription. |
| **Total Cost** is 0 on a record imported from a file. | The total is calculated in the form only; include the **Total Cost** column in the import. |

## Related pages

- [Meal Programme](../reference/meal-programme.md)
- [Daily Meal Record](../reference/daily-meal-record.md)
- [Student Meal Subscription](../reference/student-meal-subscription.md)
- [Education Settings](../getting-started/education-settings.md)
