---
title: Assessment and performance levels
order: 20
---

This workflow records assessment results and turns each score into a CBC Performance Level (PL1 to PL4). It uses Education's standard Assessment Plan and Assessment Result; Education Kenya adds the CBC fields, the level mapping and the control over when guardians can see results.

## Goal

Every submitted Assessment Result carries its CBC Performance Level, a competence statement where you want one, and, once the Head Teacher releases it, is visible to the student's guardians in the parent portal.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Instructor** or **Academic Admin** enters plans and results. Only **System Manager**, **Academic Admin** and **Head Teacher** can release results to guardians. |
| Grading scale | The scale **CBC Performance Levels** (seeded on install). Do not delete it or rename its grade codes. |
| Education setup | Academic Year, Academic Term, Student Group, Course, Assessment Group and Assessment Criteria, as for any Education assessment. |

## The performance level bands

The scale **CBC Performance Levels** maps a percentage to a level. A result takes the highest band whose threshold its percentage reaches.

| Grade code | Description | Threshold (percentage of maximum score) | Value stored on the result |
|---|---|---|---|
| PL1 | Exceeds Expectations | 80 | `PL1 - Exceeds Expectations` |
| PL2 | Meets Expectations | 65 | `PL2 - Meets Expectations` |
| PL3 | Approaches Expectations | 50 | `PL3 - Approaches Expectations` |
| PL4 | Below Expectations | 0 | `PL4 - Below Expectations` |

Open **Education → Grading Scale → CBC Performance Levels** to see or change the thresholds. The bands live only in the scale; changing a threshold changes how every new or re-saved result is mapped.

![The CBC Performance Levels grading scale](../images/assessment-and-performance-levels-01-grading-scale.png)

## Steps

### 1. Create the Assessment Plan

Open **Education → Assessment Plan** and choose **Add Assessment Plan**. Fill the standard fields (student group, course, grading scale, assessment group, maximum score and criteria). Choose **CBC Performance Levels** as the **Grading Scale**.

Scroll to **CBC Curriculum** and set the **CBC Level**, **CBC Learning Area**, **CBC Strand**, **CBC Sub-Strand** and **Assessment Method** if you want the plan tagged to the curriculum. Save.

![An Assessment Plan with the CBC Curriculum section](../images/assessment-and-performance-levels-02-assessment-plan.png)

### 2. Record results

Open **Education → Assessment Result** and choose **Add Assessment Result**, or use the Assessment Plan's result entry. Pick the student and plan, enter the scores per criterion and save.

On every save the app:

1. lets Education compute **Total Score** and **Maximum Score**;
2. divides the one by the other to get a percentage;
3. finds the matching band in **CBC Performance Levels**;
4. writes the label into **CBC Performance Level** and the grade code into **Grade**.

Nothing changes if the scale is missing or the maximum score is zero. Add a **Competence Statement** (free text) to describe what the learner can do.

![An Assessment Result showing the mapped performance level](../images/assessment-and-performance-levels-03-assessment-result.png)

Submit the result. A submitted result keeps its level; editing the scores on a submitted result is subject to Education's normal rules.

### 3. Review results by level

The **Assessment Result** list shows the **CBC Performance Level** for each result. Use the standard filters to review a class, or open the **CBC Assessment Performance Levels** bar chart on the Education home page (see [Dashboard cards and charts](../reports/dashboard-cards-and-charts.md)). From a Student form, **Kenya → View CBC History** opens the list filtered to that student.

![Assessment Result list with CBC Performance Level](../images/assessment-and-performance-levels-04-results-list.png)

### 4. Release results to guardians

A submitted result is not visible to guardians until **Guardian Published** is ticked on it. The field is on permission level 1: only **System Manager**, **Academic Admin** and **Head Teacher** may change it. Anyone else who changes it gets the standard Frappe permission error naming the roles.

Once ticked, the result appears in the guardian's and student's portal result list (see [Parent portal and consent](parent-portal-and-consent.md)). The portal shows the course, term, assessment group, total score, maximum score and grade.

## Result

Each submitted result has a performance level and grade, and only the results you released reach the portal.

## Related

- [Custom fields added to stock DocTypes](../reference/custom-fields.md)
- [Hooks and events](../developer/hooks-and-events.md)
- [Learner identifiers and profiles](learner-identifiers-and-profiles.md)
