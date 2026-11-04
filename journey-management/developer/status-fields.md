---
title: Status Field Model
order: 40
---

A [Journey Plan](../reference/journey-plan.md) has **three** status fields. They are independent: no controller, hook or script copies a value from one to another. Different parts of the app read different fields, so a journey is only consistent across the whole app when all three are kept in step by whoever (or whatever) edits them. This page lists the fields, every reader of each, and the consequences.

## The three fields

| Field | Fieldname | Options | Default | Meant for |
|---|---|---|---|---|
| Journey Status | `journey_status` | Pre-Journey, In-Progress, Completed, Cancelled | Pre-Journey | Operational lifecycle of the trip |
| Approval Status | `approval_status` | Draft, Pending Approval, Approved, Rejected, Cancelled | Draft | State of the approval process |
| Status | `status` | Draft, Approved, In Progress, Completed, Cancelled | Draft | Overall status shown in list filters, dashboards and reports |

None of them is read-only and none has *Allow on Submit* (see the field table in the [Journey Plan reference](../reference/journey-plan.md)), so after the document is submitted they cannot be edited from the form; they can only change through a workflow, an API call that uses `db_set`/`set_value` with the appropriate flags, or a data fix. Note the spelling difference: `In-Progress` (with a hyphen) in `journey_status`, `In Progress` (with a space) in `status`. Code that compares against the wrong spelling silently matches nothing.

## Who reads what

### `journey_status`

| Reader | Rule |
|---|---|
| `tracking.checkin` | Check-in is refused unless `journey_status == "In-Progress"` (`Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.`) |
| `tracking.check_overdue_checkins` | Loads journeys with `journey_status = "In-Progress"` (but see the failing grace-period query in [Hooks reference](./hooks.md#scheduler-events)) |
| `tracking.on_journey_plan_update`, `post_journey.on_journey_complete` | Fire on the transition to `Completed`; see [Hooks reference](./hooks.md#document-events) |
| `tracking.get_journey_tracking` | Returns it as `journey_status` |

### `status`

| Reader | Rule |
|---|---|
| `tracking.get_active_journeys` (TRM Command Center) | `docstatus = 1` and `status = "In Progress"` |
| `dashboard.get_compliance_kpis` | `active_journeys` counts `status = "In Progress"`, `docstatus = 1` |
| `tasks.check_expiring_journeys` | `status = "In Progress"` (the job itself is broken, see [Hooks reference](./hooks.md#scheduler-events)) |
| `webhook._handle_new_alert` | Adds a comment to journeys whose `status` is Approved or In Progress |
| Reports | [Journey Risk Summary](../reports/journey-risk-summary.md) (column and filter), [Overdue Check-ins](../reports/overdue-check-ins.md) (`status IN ('Approved', 'In Progress')`), [Destination Risk Trends](../reports/destination-risk-trends.md) and [Traveler Exposure](../reports/traveler-exposure.md) (active counts use `status IN ('Approved', 'In Progress')`) |
| Number Cards and Dashboard Charts | **Active Journeys** (`In Progress`), **Pending Approvals** (`Pending Approval`, not an option of this field), chart **Journey Status Distribution** (group by `status`) |
| Traveller portal | `MyJourneys.vue` filters its tabs by `status` (Upcoming = Draft/Approved, Active = In Progress, Completed = Completed/Cancelled) |

### `approval_status`

No Python, JavaScript or report in the app reads it. It is the `workflow_state_field` of the Journey Approval workflow (`fixtures/journey_approval_workflow.json.bak`), so it only has meaning when that workflow has been imported by hand. The workflow's states are Draft, Pending Manager Approval, Pending TRM Manager Review, Pending Security & Exec Approval, Approved, Rejected and Cancelled, which are richer than the Select options (Draft, Pending Approval, Approved, Rejected, Cancelled): a workflow state that is not an option of the Select field is a data-integrity risk when the workflow writes `approval_status`. [INFERENCE: the fixture and the field options were compared; the workflow was not run.] The sandbox has no workflow on Journey Plan (only Incident Management is installed). See [Risk-tiered approval](../workflows/risk-tiered-approval.md).

In the Journey Approval fixture, the transition conditions test `doc.overall_risk_rating`, and the Approved state sets `docstatus` 1. But the rating is only set when the Journey Plan is submitted (`on_submit`, see [Risk scoring algorithm](./risk-scoring.md#when-scoring-runs)), and on a draft it is empty (draft journey `JG-JP-2026-00020` has none). A tiered approval that depends on a rating that does not exist before submission cannot route correctly unless the rating is set by other means. [INFERENCE: from the fixture and the controller; not exercised.]

## Sandbox examples

| Journey | `journey_status` | `approval_status` | `status` | docstatus | Consistent? |
|---|---|---|---|---|---|
| JG-JP-2026-00017 | In-Progress | Approved | In Progress | 1 | Yes |
| JG-JP-2026-00018 | Pre-Journey | Approved | Approved | 1 | Yes |
| JG-JP-2026-00019 | Completed | Draft | Completed | 1 | No: `approval_status` is still Draft |
| JG-JP-2026-00020 | Pre-Journey | Draft | Draft | 0 | Yes (draft) |
| JG-JP-2026-00021 | In-Progress | Approved | In Progress | 1 | Yes |

Both consumers of in-progress journeys agree here (journeys 17 and 21 are returned by `get_active_journeys` and are the check-in candidates); had only one of the two fields been set to in-progress, the journey would have appeared in the Command Center but refused check-ins, or the reverse.

## Recommended convention

The code does not enforce this; it is the mapping implied by the readers above:

| Stage | `journey_status` | `status` | `approval_status` |
|---|---|---|---|
| Being planned | Pre-Journey | Draft | Draft |
| Approved, not departed | Pre-Journey | Approved | Approved |
| Travelling | In-Progress | In Progress | Approved |
| Finished | Completed | Completed | Approved |
| Cancelled | Cancelled | Cancelled | Cancelled |

Set all three together. If you automate it, do it in one place: a single `on_update` handler or a Server Script that writes `status` from `journey_status`, rather than scattering `db_set` calls. Before changing any value, read the readers table above: changing `status` affects reports and dashboards, changing `journey_status` affects check-ins and the post-journey automation.

## Fixing the model

A clean fix is to derive `status` from the other two in `JourneyPlan.before_save`/`on_update_after_submit` and mark the field read-only, or to point the readers at `journey_status` alone. Either change touches the files in the two tables above; update the [Journey Plan reference page](../reference/journey-plan.md) and this page when you do.
