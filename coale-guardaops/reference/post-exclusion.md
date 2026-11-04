---
title: Post Exclusion
order: 70
---

**Post Exclusion** is a child-table DocType with an employee, a reason and a date, meant to record guards who must not be posted somewhere. It exists in the source but is not wired into anything.

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Employee** | `employee` | Link | Yes | Excluded guard. |
| **Employee Name** | `employee_name` | Data |  | Read-only. Fetched from `employee.employee_name`. |
| **Reason** | `reason` | Small Text |  | Why the guard is excluded. |
| **Exclusion Date** | `exclusion_date` | Date |  | Date the exclusion applies from. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`). No Table field in any DocType of the app points at it, so it cannot currently be added to a form. Links to the stock **Employee**.

> **Unverified:** the sandbox shows no form that uses it; this page is written from the DocType JSON only.

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller logic (`class PostExclusion(Document): pass`). A search of the app's Python, JavaScript, Vue and Kotlin sources finds no reference to it: rosters, deployments and standby assignment do not check exclusions. Treat it as reserved for a future feature.

## Related pages

- [Guard Post](guard-post.md)
- [Roster Line](roster-line.md)
