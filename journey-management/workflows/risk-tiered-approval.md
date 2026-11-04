---
title: Risk-tiered Approval
order: 20
---

The app ships a Frappe Workflow, **Journey Approval**, that is meant to route a Journey Plan to a higher approver as its risk rating goes up. This page describes the workflow exactly as the fixture defines it, how to import it, and the reasons it cannot complete a journey as shipped. Read it before you import the workflow on a live site.

> **Status of this page.** The workflow is not active on the sandbox (only Incident Management is), so none of the transitions below was run. Every statement under "Why it does not work as shipped" is derived from the fixture, the Journey Plan JSON and Frappe's own source, and is marked as such.

## Goal

A journey is approved by the manager level that matches its risk: Journey Manager for Low and Moderate, TRM Manager for Medium, Journey Security Officer for High and Extreme.

## Prerequisites

- The fixture file `fixtures/journey_approval_workflow.json.bak` in the app. It is not auto-loaded: `hooks.py` exports fixtures only for Role and for the Workflows named Incident Management and Journey Approval, and the file is named `.json.bak`, so `bench migrate` does not import it. See [Installation](../getting-started/installation.md#5-import-the-workflows).
- The roles **TRM Manager**, **Journey Manager**, **Journey Security Officer**; see [Roles and permissions](../getting-started/roles-and-permissions.md).

## What the fixture defines

Workflow **Journey Approval** on DocType **Journey Plan**; the state is stored in the field `approval_status`; active; e-mail alerts off.

### States

| State | docstatus | Who may edit | Style |
|---|---|---|---|
| Draft | 0 | TRM Manager | |
| Pending Manager Approval | 0 | Journey Manager | Primary |
| Pending TRM Manager Review | 0 | TRM Manager | Warning |
| Pending Security & Exec Approval | 0 | Journey Security Officer | Danger |
| Approved | 1 | TRM Manager | Success |
| Rejected | 0 | TRM Manager | Danger |
| Cancelled | 2 | TRM Manager | |

### Transitions

| From | Action | To | Allowed role | Condition |
|---|---|---|---|---|
| Draft | Submit for Approval | Pending Manager Approval | TRM Manager | |
| Pending Manager Approval | Approve | Approved | Journey Manager | `doc.overall_risk_rating in ('Low', 'Moderate')` |
| Pending Manager Approval | Escalate to TRM | Pending TRM Manager Review | Journey Manager | `doc.overall_risk_rating in ('Medium', 'High', 'Extreme')` |
| Pending Manager Approval | Reject | Rejected | Journey Manager | |
| Pending TRM Manager Review | Approve | Approved | TRM Manager | `doc.overall_risk_rating == 'Medium'` |
| Pending TRM Manager Review | Escalate to Security | Pending Security & Exec Approval | TRM Manager | `doc.overall_risk_rating in ('High', 'Extreme')` |
| Pending TRM Manager Review | Reject | Rejected | TRM Manager | |
| Pending Security & Exec Approval | Approve | Approved | Journey Security Officer | |
| Pending Security & Exec Approval | Reject | Rejected | Journey Security Officer | |
| Approved | Cancel Journey | Cancelled | TRM Manager | |

The intended flow:

```
Draft -> Pending Manager Approval -+-> Approved                      (Low, Moderate)
                                   +-> Pending TRM Manager Review -+-> Approved   (Medium)
                                   |                               +-> Pending Security & Exec Approval -> Approved   (High, Extreme)
                                   +-> Rejected
```

## Steps (intended use)

1. Import the workflow (see Installation, step 5). Reload the browser.
2. Create the Journey Plan; as TRM Manager click **Actions → Submit for Approval**.
3. As the approver for the next state, use the **Actions** menu to Approve, Escalate or Reject.
4. When the state is **Approved** the document is submitted (docstatus 1), which creates the Risk Assessment ([Risk-scored journey plan](./risk-scored-journey-plan.md)).

![Journey Plan form: the workflow state would show in the title area and the Actions menu](../images/journey-plan-01-form.png)

## Why it does not work as shipped

Each point stands on its own; any one of them stops the flow.

| # | Problem | Evidence |
|---|---|---|
| 1 | **The rating the conditions test does not exist yet.** `overall_risk_rating` is set only by `JourneyPlan.on_submit`. In `Pending Manager Approval` the document is still a draft, so the field is empty and neither *Approve* (Low, Moderate) nor *Escalate to TRM* (Medium, High, Extreme) is offered. Only *Reject* is left. | `journey_plan.py` `_create_risk_assessment` (sets the rating with `db_set`); fixture conditions. Draft journey `JG-JP-2026-00020` on the sandbox has no rating. |
| 2 | **The state names are not options of the field.** `approval_status` is a Select with the options Draft, Pending Approval, Approved, Rejected, Cancelled. The workflow writes `Pending Manager Approval`, `Pending TRM Manager Review` and `Pending Security & Exec Approval`, and Frappe validates Select values on save (`base_document._validate_selects`, called from `Document._validate`), failing with `Approval Status cannot be "Pending Manager Approval". It should be one of ...`. | Journey Plan JSON; `frappe/model/base_document.py` and `document.py` in the sandbox's Frappe 16.26.3. [INFERENCE: not run, because the workflow is not imported on the sandbox.] |
| 3 | **The approvers cannot submit.** The *Approved* state has docstatus 1, so applying the action submits the document, which needs the Submit right on Journey Plan. Only System Manager and TRM Manager have it. A Journey Manager or Journey Security Officer would be refused. | Permission table on [Journey Plan](../reference/journey-plan.md); `frappe/model/document.py` `check_permission("submit")`. |
| 4 | **A second status vocabulary.** Even when the workflow works, `approval_status` is read by no code in the app (the Command Center and reports read `status`), so an approved journey is not automatically "Approved" in the dashboards. | [Status Field Model](../developer/status-fields.md) |
| 5 | **The "Approval Status" and "Pending Approvals" card do not match.** The Number Card **Pending Approvals** counts `status = Pending Approval`, which is not an option of `status`, so it always counts 0. | Install fixture for the card; Journey Plan `status` options. |

## What this means in practice

- **Do not rely on risk-tiered approval today.** The reliable controls are (a) who has the Submit right on Journey Plan (System Manager and TRM Manager only) and (b) the Risk Assessment rating shown on the form after submission.
- To make approval work, the app needs: approval before submission to be decided on a rating that exists (score the journey in `before_save` or `validate`), `approval_status` options extended to the workflow's state names (or the workflow bound to a Workflow State field in a Custom Field), and the Submit right given to the approving roles. These changes are code changes; see [Extending the app](../developer/extending.md).

## Verify

If you do import the workflow on a test site:

1. **Desk → Workflow → Journey Approval** shows the seven states and ten transitions above and `Is Active`.
2. Open a draft Journey Plan as a TRM Manager. The **Actions** menu offers *Submit for Approval*. Record exactly what the click does; the points above predict the Select error.
3. Remove the workflow again (set it inactive) before using the site for real journeys.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Journey Approval is not in the Workflow list | The file is `.json.bak` and is not auto-imported | `bench --site <site> import-doc <path-to-copy-of-the-file>.json`; see Installation |
| `Approval Status cannot be "Pending Manager Approval"...` | Problem 2 | Extend the field options or change the state field |
| No *Approve* button for a Journey Manager | Problem 1 (no rating yet) or problem 3 (no Submit right) | See above |
| `Not a valid Workflow Action` or `Workflow State transition not allowed from <from> to <to>` | The user's role is not in the transition's allowed role, or the condition is false | Check the role and the condition in the tables |
| `Self approval is not allowed` | Raised when a transition has self approval switched off; the fixture does not set `allow_self_approval`, so Frappe's default (on) applies | Not expected with this fixture |

## Related pages

- [Reference index](../reference/README.md)
- [Risk-scored Journey Plan](./risk-scored-journey-plan.md)
- [Incident management and post-journey review](./incident-management-and-post-journey-review.md) (the other workflow, which does work)
- [Journey Plan](../reference/journey-plan.md)
