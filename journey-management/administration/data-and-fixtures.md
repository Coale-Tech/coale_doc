---
title: Data and Fixtures
order: 60
---

What the app creates when it is installed, what ships as fixtures, how to import the two workflows by hand, and how to load or remove the demo data set. Everything here is read from `hooks.py`, `install.py`, `fixtures/` and `demo/setup_demo_data.py`.

## What `bench install-app` creates

`hooks.py` sets `after_install = "journey_management.install.after_install"`, which creates, if they do not already exist:

| Record | Values |
|---|---|
| [Travel Policy](../reference/travel-policy.md) (single) | destination risk weight 0.6, traveller risk weight 0.4, thresholds Low 20, Moderate 40, Medium 60, High 80, provider **Mock** |
| [Push Notification Settings](../reference/push-notification-settings.md) (single) | push disabled |
| Number Cards | Active Journeys, High Risk Journeys, Open Incidents, Pending Approvals, Total Travelers, Risk Assessments, Destination Profiles, Geofence Zones |
| Dashboard Charts | Monthly Incidents (line), Journey Status Distribution (donut), Risk Rating Distribution (donut), Incident Severity Breakdown (donut), Monthly Journey Plans (line), Risk Assessments Trend (bar) |

It prints `JourneyGuard: Default settings created.` and `JourneyGuard: Workspace cards and charts created.`. The **Journey Management** workspace (cards for Journey Operations, Risk Management and Setup & Configuration, with the number cards and charts above) and the desktop icons ship in the app and are loaded by `bench migrate`.

The install does **not** create roles, workflows, Alert Configurations, Destination Risk Profiles, Traveler Profiles or any other master data. Set up data in this order after install: Travel Policy (check the provider, see [Troubleshooting](./troubleshooting.md#5-risk-scores-overwritten-daily-by-the-mock-provider)), roles and workflows (below), Destination Risk Profiles, Traveler Profiles, Approved Vendors, Traveler Briefings, Alert Configurations, SMS Settings, then Journey Plans.

## Fixtures

`hooks.py` declares two fixture exports:

```python
fixtures = [
  {"doctype": "Role", "filters": [["name", "in", ["Traveler", "TRM Manager",
      "Journey Security Officer", "Journey Manager", "Journey HR Manager", "Journey Executive"]]]},
  {"doctype": "Workflow", "filters": [["name", "in", ["Incident Management", "Journey Approval"]]]},
]
```

Frappe reads `fixtures/role.json` and `fixtures/workflow.json` on every `bench migrate`. In the repository **both files contain an empty list (`[]`)**, so migrate imports nothing from them. The workflow definitions sit next to them under other names:

| File | Content | Loaded by migrate? |
|---|---|---|
| `fixtures/incident_management_workflow.json` | Workflow **Incident Management** (Incident Report) | No (name does not match `workflow.json`) |
| `fixtures/journey_approval_workflow.json.bak` | Workflow **Journey Approval** (Journey Plan) | No (`.bak`) |
| `fixtures/incident_management_workflow.json.bak` | backup copy of the Incident Management workflow | No |
| `fixtures/role.json`, `fixtures/workflow.json` | `[]` | Yes, but empty |

The role named **Security Officer**, which the notification and access-check code addresses, is not in the fixtures filter at all (see [Troubleshooting](./troubleshooting.md#6-settings-that-look-active-but-do-nothing)).

## Roles

Create these roles (Desk → Role) on a fresh site; the sandbox has them plus `Security Officer`:

| Role | Purpose (INSTALL.md) | Desk access |
|---|---|---|
| Traveler | Client contacts who travel | none intended (`desk_access` 0 in `utils/setup.py`) |
| TRM Manager | Full system access, approvals | yes |
| Journey Security Officer | Field operations, incident management | yes |
| Journey Manager | Journey planning and coordination | yes |
| Journey HR Manager | Employee and training management | yes |
| Journey Executive | Executive oversight, dashboards | yes |
| Security Officer | Addressed by the SOS, geofence and missed-check-in e-mail and SMS code and by the Journey access check; **not** in the app's fixtures | yes |

DocType permissions per role are in the [roles and permissions page](../getting-started/roles-and-permissions.md) and on each reference page.

## Workflows

Import on a bench with Frappe's `import-doc` command. **INSTALL.md step 5 passes the `.json.bak` file directly; that fails**, because `frappe.core.doctype.data_import.data_import.import_doc` raises `NotImplementedError: Only .json files can be imported` for any other extension (read in the Frappe source). Copy the backup to a `.json` name first:

```bash
cd apps/journey_management/journey_management/fixtures
bench --site <site> import-doc incident_management_workflow.json
cp journey_approval_workflow.json.bak /tmp/journey_approval_workflow.json
bench --site <site> import-doc /tmp/journey_approval_workflow.json
```

Then clear the site cache from the Desk (**Reload** in the user menu) or with the bench `clear-cache` command. Use absolute paths if you run `import-doc` from the bench root. Import the roles first: a workflow state or transition naming a role that does not exist fails validation. [Unverified: the commands were not run on the sandbox; the sandbox's workflows were imported by hand earlier by another route.]

### Incident Management (Incident Report)

State field `workflow_state`; active; no condition expressions. Document status of every state is 0 (draft), so the document stays editable; the incident `status` field is **not** updated by the workflow, it is a separate field.

| State | Edit allowed for |
|---|---|
| Open | Journey Security Officer |
| In Progress | Journey Security Officer |
| Escalated | TRM Manager |
| Resolved | TRM Manager |
| Closed | TRM Manager |

| From | Action | To | Allowed roles |
|---|---|---|---|
| Open | Start Investigation | In Progress | Journey Security Officer, TRM Manager |
| Open | Escalate | Escalated | Journey Security Officer, TRM Manager |
| In Progress | Resolve | Resolved | Journey Security Officer, TRM Manager |
| In Progress | Escalate | Escalated | Journey Security Officer, TRM Manager |
| Escalated | De-escalate | In Progress | TRM Manager, Journey Executive |
| Escalated | Resolve | Resolved | TRM Manager, Journey Executive |
| Resolved | Close | Closed | TRM Manager |
| Resolved | Reopen | In Progress | TRM Manager |

See [Incident Management and Post-Journey Review](../workflows/incident-management-and-post-journey-review.md) for the process.

### Journey Approval (Journey Plan)

State field `approval_status`; active.

| State | Document status | Edit allowed for |
|---|---|---|
| Draft | 0 | TRM Manager |
| Pending Manager Approval | 0 | Journey Manager |
| Pending TRM Manager Review | 0 | TRM Manager |
| Pending Security & Exec Approval | 0 | Journey Security Officer |
| Approved | 1 (submitted) | TRM Manager |
| Rejected | 0 | TRM Manager |
| Cancelled | 2 | TRM Manager |

| From | Action | To | Role | Condition |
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

The rating-based conditions read `overall_risk_rating`, a read-only field that the code sets only in the Journey Plan's `on_submit` (when the Risk Assessment is created), while this workflow submits the plan (document status 1) only when it reaches *Approved*. So on a plan that has not been submitted the field is empty and, by reading the code, none of the three rating-conditioned transitions can be offered [INFERENCE; see [Risk-tiered Approval](../workflows/risk-tiered-approval.md) for the process as observed]. The workflow's state names (for example *Pending Manager Approval*) are also not among the `approval_status` Select options of the Journey Plan DocType (Draft, Pending Approval, Approved, Rejected, Cancelled); how Frappe stores such a value in a Select field was not tested.

## Demo data

`demo/setup_demo_data.py` populates a site with sample records: Destination Risk Profiles, Approved Vendors, Traveler Briefings, Alert Configurations, Contacts, Traveler Profiles, Journey Plans (with team, destinations, transport and accommodation), Risk Assessments, Risk Treatment Plans, Geofence Zones, Incident Reports and Briefing Assignments. Run it from the bench:

```bash
bench --site <site> execute journey_management.demo.setup_demo_data.execute
```

The data is written for a specific group of eleven subsidiary companies (it looks up a fixed list of company names, currencies and countries), so it expects those Companies and their Customers to exist. [INFERENCE: on a site without them the script will fail or create nothing useful; not tried.] Do not run it on a production site.

> **Warning: `teardown()` is not limited to demo records.** `journey_management.demo.setup_demo_data.teardown` (run the same way) cancels and deletes **all** Incident Reports, Briefing Assignments, Geofence Zones, Risk Treatment Plans, Risk Assessments, Journey Plans, Traveler Profiles, Approved Vendors, Traveler Briefings, Destination Risk Profiles and Alert Configurations on the site, and clears the risk-assessment links on all plans. Only the Contacts it deletes are limited to demo e-mail addresses. Never run it where real data exists.

## Exporting your own changes

To export Roles and Workflows that match the `fixtures` filter back into the app: `bench --site <site> export-fixtures --app journey_management`. This **overwrites** `fixtures/role.json` and `fixtures/workflow.json` with the site's current records, which would make the roles and both workflows load automatically on later migrations (the stated fix for the empty fixture files). The Security Officer role is not exported unless you add it to the filter in `hooks.py`.

## Related

[Scheduled jobs](./scheduled-jobs.md) · [Troubleshooting](./troubleshooting.md) · [Hooks (developer)](../developer/hooks.md)
