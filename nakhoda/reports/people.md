---
title: People
order: 110
---

The People dashboard (sidebar **People**, route `/nakhoda/hr-intelligence`) shows headcount, who is leaving, what payroll costs and whether departments are healthy. It reads Employee, Attendance and Salary Slip.

## Who uses it

HR managers and HR users only. Because it exposes aggregate payroll, it needs an HR role as well as DocType permissions.

## Filters

Period from `FISCAL_PERIOD_RANGES`, default TTM (passed through `canonical_period`).

## Tabs

Workforce overview, Attrition & retention, Payroll & compensation, Department health, Workforce planning.

## What it shows and how

| Measure | Notes |
|---|---|
| Headcount bridge | Opening, hires, exits, closing |
| Attrition rate | Voluntary and involuntary exits |
| Attendance rate, late arrivals, marked absent | From Attendance and Employee Checkin |
| Payroll | Total payroll, average salary, cost per employee, deduction rate, from Salary Slips. With none: "No salary slip records", shown as no data, never 0 |
| Composition | By department, employment type and gender |
| Department health | Named departments, unassigned, largest, single-person departments |
| Workforce plan | Hiring need, growth-based hires, exits (FC). "Hiring urgency: High when the need exceeds 10% of headcount" |

**Attrition risk** is a transparent heuristic, labelled "Score out of 100, a heuristic from attrition and attendance, not a fitted model":

| Condition | Adds | Reason shown |
|---|---|---|
| Attrition above 20% (`ATTRITION_CRITICAL_PCT`) | 55 | "Critical attrition levels" |
| Otherwise attrition above 15% (`ATTRITION_HIGH_PCT`) | 30 | "High current attrition rate" |
| Attendance rate below 90% | 20 | "Low attendance rate" |

Level is **high** above 50, **medium** above 30, otherwise **low**. Forecast attrition is the actual rate times 1.2 when the score is above 50, times 1.1 when above 30, otherwise unchanged.

The cache key is `insights_ml_hr_overview:v3:<period>`.

## Permissions

You need read on both `Employee` and `Salary Slip`, and the role `HR Manager` or `HR User` (`HR_AGGREGATE_ROLES`, checked against your roles). Failure: "Not permitted to view HR aggregate analytics". The role check exists so that any user with the plain Employee role cannot read aggregate payroll. The page message is "Ask an administrator for Employee read access." Empty state: "No employees yet", with the action "Add an employee".
