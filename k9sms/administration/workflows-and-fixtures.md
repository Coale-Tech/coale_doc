---
title: Workflows, notifications and fixtures
order: 20
---

Everything the app installs into a site besides its DocTypes. Fixtures are exported from a site by `bench export-fixtures` and imported when the site is migrated (the list is `fixtures` in `hooks.py`).

## Fixtures

| Fixture | Filter | Contents |
|---|---|---|
| Role | name like `K9%` | The nine K9 roles. |
| Workflow | all | K9 Incident Report Workflow, K9 Medical Leave Workflow. |
| K9 Scent Type | all | Seeded scent types (narcotic, explosive, ...). |
| K9 System Settings | all | The settings single with defaults. |
| K9 Training Program Template | `program_category` in Patrol Bite Work, Narcotics Detection, Explosives Detection | Three templates with sessions. |

Other files in `fixtures/` (`k9_breed.json`, `k9_specialization.json`, `k9_vaccine_type.json`, `notification.json`, `scheduled_job_type.json`, `server_script.json`) are used by `install.py` and by the notification/job setup; `server_script.json` is empty. After install, [K9 Breed](../reference/k9-breed.md), [K9 Specialization](../reference/k9-specialization.md) and [K9 Vaccine Type](../reference/k9-vaccine-type.md) hold seed rows. The `after_install` hook prints `K9 Management System installed successfully!`. A pre-sync patch `k9sms.patches.create_k9_roles` creates the nine roles (see [Roles and permissions](../getting-started/roles-and-permissions.md)).

## Roles

K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Veterinarian, K9 Quartermaster, K9 Handler, K9 Kennel Technician, K9 Legal, K9 Auditor (all `desk_access = 1`). `k9sms.utils.check_app_permission` shows the app on the apps screen only to these roles, System Manager and Administrator, never to Website Users.

## K9 Incident Report Workflow

State field `workflow_state`, active.

| State | docstatus | Editable by |
|---|---|---|
| Draft | 0 | K9 Handler |
| Pending Commander Review | 0 | K9 Unit Commander |
| Pending Legal Review | 0 | K9 Legal |
| Closed | 1 | All |
| Rejected | 0 | K9 Handler |

| From | Action | To | Allowed role | Condition |
|---|---|---|---|---|
| Draft | Submit for Review | Pending Commander Review | K9 Handler | |
| Pending Commander Review | Approve | Pending Legal Review | K9 Unit Commander | `doc.incident_type in ['Use of Force', 'Bite Incident', 'K9 Injury']` |
| Pending Commander Review | Approve and Close | Closed | K9 Unit Commander | |
| Pending Commander Review | Reject | Rejected | K9 Unit Commander | |
| Pending Legal Review | Approve and Close | Closed | K9 Legal | |
| Pending Legal Review | Reject | Rejected | K9 Legal | |
| Rejected | Resubmit | Pending Commander Review | K9 Handler | |

Closing submits the document (docstatus 1). See [K9 Incident Report](../reference/k9-incident-report.md).

## K9 Medical Leave Workflow

State field `workflow_state`, active.

| State | docstatus | Editable by |
|---|---|---|
| Pending | 0 | K9 Handler |
| Approved | 1 | All |
| Active | 1 | K9 Veterinarian |
| Completed | 1 | All |
| Cancelled | 2 | All |

| From | Action | To | Allowed roles |
|---|---|---|---|
| Pending | Approve | Approved | K9 Veterinarian, K9 Unit Commander |
| Pending | Cancel | Cancelled | K9 Veterinarian, K9 Unit Commander |
| Active | Complete | Completed | K9 Veterinarian |

No transition leads from Approved to Active, so a leave cannot reach `Active` through the workflow. The K9 status changes to Medical Leave when the leave document is submitted (`k9sms.events.medical_leave.update_k9_status` on submit), which happens on reaching Approved. See [K9 Medical Leave](../reference/k9-medical-leave.md).

The frontend applies workflow actions through `k9sms.api.workflow.get_workflow_actions` and `apply_workflow_action` ([Frontend APIs](./frontend-apis.md)).

## Notification rules

Four rules from `fixtures/notification.json`, all `channel` Email:

| Name | DocType | Event | Recipients | Subject |
|---|---|---|---|---|
| K9 Certification Expiring | K9 Certification | Days Before `expiry_date`, 30 days | document field `owner` | `K9 Certification Expiring Soon` |
| K9 Vaccination Due | K9 Profile | Days Before `next_vaccination_due`, 7 days | role K9 Veterinarian; document field `current_handler` | `K9 Vaccination Due Soon` |
| K9 Incident Report Submitted | K9 Incident Report | New | roles K9 Unit Commander, K9 Legal | `New K9 Incident Report Submitted` |
| K9 Weight Alert | K9 Weight Log | New | role K9 Veterinarian; document field `owner` | `K9 Weight Change Alert` |

On the sandbox site all four records exist with `enabled = 0` (the fixture file does not set `enabled`). Enable them under **Notification** and make sure an outgoing Email Account exists; otherwise emails only queue.

> **Unverified:** the sandbox never sent mail, so delivery of the document-field recipients (`current_handler` is an Employee link, not a User) was not tested. Prefer role recipients if mail does not arrive.

## Related pages

- [Scheduled jobs](./scheduled-jobs.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
- [Administration index](./README.md)
