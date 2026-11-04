---
title: Roles and permissions
order: 30
---

Access in K9 Management System is controlled by nine roles created by the app, by the standard `System Manager` role, and by two workflow definitions that restrict who may move an incident report or a medical leave to the next state.

![Role list filtered to the K9 roles](../images/roles-and-permissions-01-role-list.png)

## The roles

All nine roles are created with desk access. Descriptions come from the patch `k9sms.patches.create_k9_roles` where one is given there.

| Role | Intended use |
|------|--------------|
| K9 System Manager | Full system administration access |
| K9 Unit Commander | Unit leadership with approval authority and dashboard access |
| K9 Training Supervisor | Training program management and certification oversight |
| K9 Veterinarian | Medical records, vaccinations, medical leave |
| K9 Quartermaster | Diet plans, feeding, vehicles, kennel stock |
| K9 Handler | Day-to-day logging against the dog the handler works |
| K9 Kennel Technician | Kennel care: feeding, weights, draft medical entries |
| K9 Legal | Legal review of incidents |
| K9 Auditor | Read-only audit access |

Three more role names appear in DocType permissions but are not created by the app: `K9 Manager` and `K9 Trainer` (on K9 Training Program, K9 Training Program Template and K9 Monthly Training Record). They exist only if an administrator creates them. Until then the training programs and templates are editable only by `System Manager`.

## App-level access

`k9sms.utils.check_app_permission` decides whether the **K9 Management System** tile appears on the Apps screen: Administrator always; Website Users never; everyone else needs System Manager or one of the nine K9 roles.

The Vue frontend and the whitelisted API methods have their own checks:

| Check | Rule |
|-------|------|
| `validate_authenticated` | Rejects guests |
| `validate_mobile_auth` (feeding log, start and end deployment APIs) | Requires K9 Handler, K9 Unit Commander, K9 Training Supervisor, K9 System Manager, Administrator or System Manager |
| `validate_k9_access` (APIs that read or write one dog) | The caller must be the dog's `current_handler` or hold K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Veterinarian, K9 Quartermaster or K9 Handler. Denials are written to the [security audit log](../workflows/security-audit-and-emergency-card.md) as `k9_access_denied` |

## Permission matrix

Rights are written as letters: `r` read, `w` write, `c` create, `d` delete, `s` submit, `x` cancel, `a` amend. Only permission level 0 is shown. Child tables inherit the rights of their parent and are omitted. `Submittable` means the DocType has a draft, submitted and cancelled lifecycle (see the workflow pages).

| Module | DocType | Submittable | Roles and rights |
|---|---|---|---|
| K9 Health | K9 Medical Leave | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcds`<br>K9 Unit Commander: `rwcs`<br>K9 Veterinarian: `rwcs`<br>K9 Handler: `rwc`<br>K9 Kennel Technician: `rwc` |
| K9 Health | K9 Medical Record | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Veterinarian: `rwcsx`<br>K9 Handler: `rwc`<br>K9 Kennel Technician: `rwc` |
| K9 Health | K9 Vaccine Type | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcd`<br>K9 Veterinarian: `rwc`<br>K9 Handler: `r` |
| K9 Health | K9 Weight Log | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Veterinarian: `rwcsx`<br>K9 Handler: `rwcs`<br>K9 Kennel Technician: `rwcs` |
| K9 Health | Veterinary Provider | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcd`<br>K9 Unit Commander: `rwc`<br>K9 Veterinarian: `rwc`<br>K9 Handler: `r` |
| K9 Logistics | K9 Diet Plan | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Quartermaster: `rwcsx`<br>K9 Handler: `rwcsx`<br>K9 Veterinarian: `rw`<br>K9 Kennel Technician: `r`<br>K9 Auditor: `r` |
| K9 Logistics | K9 Feeding Log | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Quartermaster: `rwcsx`<br>K9 Handler: `rwcsx`<br>K9 Kennel Technician: `rwcsx`<br>K9 Auditor: `r` |
| K9 Logistics | K9 Vehicle | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcd`<br>K9 Unit Commander: `rwc`<br>K9 Quartermaster: `rwc`<br>K9 Handler: `r` |
| K9 Management | K9 Breed | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcd`<br>K9 Unit Commander: `rwc`<br>K9 Veterinarian: `r`<br>K9 Handler: `r` |
| K9 Management | K9 Handler Assignment | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Handler: `r` |
| K9 Management | K9 Kennel Facility | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcd`<br>K9 Unit Commander: `rwc`<br>K9 Quartermaster: `rw`<br>K9 Handler: `r` |
| K9 Management | K9 Profile | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcd`<br>K9 Unit Commander: `rwc`<br>K9 Handler: `r`<br>K9 Training Supervisor: `rwc`<br>K9 Veterinarian: `rwc`<br>K9 Kennel Technician: `r`<br>K9 Quartermaster: `r`<br>K9 Legal: `r`<br>K9 Auditor: `r` |
| K9 Management | K9 Scent Type | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Training Supervisor: `rwc`<br>K9 Handler: `r` |
| K9 Management | K9 Security Audit Log | no | K9 Auditor: `r`<br>K9 System Manager: `rd`<br>System Manager: `rwcd` |
| K9 Management | K9 System Settings | no | System Manager: `rwcd`<br>K9 System Manager: `rwc`<br>K9 Unit Commander: `r`<br>K9 Auditor: `r` |
| K9 Operations | K9 Deployment | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Handler: `rwcsx`<br>K9 Auditor: `r` |
| K9 Operations | K9 Incident Report | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Handler: `rwcsx`<br>K9 Legal: `rwcsx`<br>K9 Auditor: `r` |
| K9 Training | K9 Certification | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Training Supervisor: `rwcsx`<br>K9 Handler: `rwcs`<br>K9 Auditor: `r` |
| K9 Training | K9 Monthly Training Record | no | System Manager: `rwcd`<br>K9 Manager: `rwcd`<br>K9 Trainer: `rwc` |
| K9 Training | K9 Specialization | no | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcd`<br>K9 Unit Commander: `rwc`<br>K9 Training Supervisor: `rwc`<br>K9 Handler: `r` |
| K9 Training | K9 Training Compliance Report | no | System Manager: `rwcd`<br>K9 System Manager: `rwcd`<br>K9 Unit Commander: `r`<br>K9 Training Supervisor: `rw`<br>K9 Auditor: `r` |
| K9 Training | K9 Training Log | yes | System Manager: `rwcdsxa`<br>K9 System Manager: `rwcdsx`<br>K9 Unit Commander: `rwcsx`<br>K9 Training Supervisor: `rwcsx`<br>K9 Handler: `rwcsx`<br>K9 Auditor: `r` |
| K9 Training | K9 Training Program | no | System Manager: `rwcd`<br>K9 Manager: `rwcd`<br>K9 Trainer: `r`<br>K9 Handler: `r` |
| K9 Training | K9 Training Program Template | no | System Manager: `rwcd`<br>K9 Manager: `rwcd`<br>K9 Trainer: `r` |

How to read the matrix:

- **Approval roles** are the ones holding `s` on a submittable DocType. A K9 Handler can submit deployments, incident reports, training logs, diet plans, feeding logs and weight logs but not handler assignments (read only) or medical records (no submit).
- **K9 Unit Commander** has write and submit on almost every operational DocType, no rights on the audit log, and read on K9 System Settings.
- **K9 Auditor** is read-only everywhere and is the only non-administrator role that can read the K9 Security Audit Log; K9 System Manager can read and delete log rows but not edit them.
- **K9 Profile** write access is limited to System Manager, K9 System Manager, K9 Unit Commander, K9 Training Supervisor and K9 Veterinarian. Handlers, kennel technicians, quartermasters, legal and auditors can only read profiles.

## Workflow roles

| Workflow | Transition | Role allowed |
|----------|-----------|--------------|
| K9 Incident Report Workflow | Draft to Pending Commander Review (Submit for Review) | K9 Handler |
| | Pending Commander Review to Pending Legal Review (Approve), only for Use of Force, Bite Incident and K9 Injury | K9 Unit Commander |
| | Pending Commander Review to Closed (Approve and Close) or to Rejected (Reject) | K9 Unit Commander |
| | Pending Legal Review to Closed (Approve and Close) or to Rejected (Reject) | K9 Legal |
| | Rejected to Pending Commander Review (Resubmit) | K9 Handler |
| K9 Medical Leave Workflow | Pending to Approved (Approve), Pending to Cancelled (Cancel) | `K9 Veterinarian,K9 Unit Commander` (stored as one comma-joined role string) |
| | Active to Completed (Complete) | K9 Veterinarian |

Details and the observed behaviour of both workflows are on [Incident reports and court pack](../workflows/incident-reports-and-court-pack.md) and [Health and veterinary records](../workflows/health-welfare-and-veterinary-records.md).

## Granting roles

1. Open the user in the User list, add the roles under **Roles**, and save.
2. For handlers, also link the user to an HR `Employee` record: assignments, deployments and training logs reference Employees, and the dog's `current_handler` is an Employee, not a user. The permission check `validate_k9_access` compares `current_handler` with the user name, so the handler shortcut only works if the Employee ID equals the user name; in normal ERPNext data they differ and the dog's handler relies on holding the K9 Handler role instead.
3. Test with a second browser session: open a K9 Profile as the new user and confirm the Apps screen shows the K9 tile.
