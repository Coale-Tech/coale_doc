---
title: First-run checklist
order: 40
---

Follow the steps in order; each one creates records that the next one links to. The right-hand column names the DocType page or workflow that explains the step in depth.

## 1. Site prerequisites

| # | Step | Why |
|---|------|-----|
| 1 | `bench --site <site> migrate` after installing `k9sms` | Creates the roles, reference data, workflows, notifications and scheduled jobs ([Installation](installation.md)) |
| 2 | Run `bench --site <site> execute k9sms.k9_logistics.doctype.k9_feeding_log.migrate_stock_entry_improvements.execute` | Creates the two retry settings on `System Settings` that the Feeding Log reads when it submits a Stock Entry. Without them a submitted Feeding Log fails with `Field k9_stock_entry_max_retries does not exist on System Settings`, observed on the sandbox before the script was applied |
| 3 | Confirm the scheduler is enabled (`bench --site <site> doctor`) | The six K9 jobs only run when it is |
| 4 | Create a Company, a Fiscal Year covering today and at least one Warehouse | Feeding Logs create a Stock Entry in that Company; the stock check skips when no Company or Fiscal Year exists |
| 5 | Create a Department for the unit | `K9 Profile.department` is required |
| 6 | Create an `Employee` record for every handler, trainer and instructor | Handler fields on assignments, deployments, incidents, training logs and monthly records are links to `Employee` |

## 2. Users and roles

Create users and give them the K9 roles ([Roles and permissions](roles-and-permissions.md)). At minimum one K9 System Manager, one K9 Unit Commander, one K9 Handler and one K9 Veterinarian are needed to exercise the whole workflow set, because approvals are role-gated.

## 3. Settings

Open **K9 System Settings** and confirm the compliance hours, period and delivery method. Set `training_report_recipients` if reports should go to named addresses instead of the K9 Unit Commanders ([System settings](system-settings.md)).

## 4. Master data

| # | Create | Notes |
|---|--------|-------|
| 7 | **K9 Breed** | Five breeds are shipped (German Shepherd, Belgian Malinois, Dutch Shepherd, Labrador Retriever, Bloodhound). Add any others |
| 8 | **K9 Specialization** | Five shipped: Narcotics Detection, Explosives Detection, Patrol / Apprehension, Tracking / Trailing, Search and Rescue |
| 9 | **K9 Scent Type** | 17 scent types are shipped, used in training session plans and monthly records |
| 10 | **K9 Vaccine Type** | Rabies, Rabies (3-Year), DHPP (Distemper/Parvo), Bordetella, Leptospirosis shipped |
| 11 | **Veterinary Provider** | None shipped; a Medical Record requires one |
| 12 | **K9 Kennel Facility** | At least one; link a Warehouse if the kennel holds feed stock ([Handler assignment and kennels](../workflows/handler-assignment-and-kennels.md)) |
| 13 | **K9 Vehicle** | Optional; link it from the dog's Assignment tab ([Logistics and feeding](../workflows/logistics-and-feeding.md)) |
| 14 | **K9 Training Program Template** | Three shipped (4-week narcotics, 4-week explosives, 5-week patrol bite work) |

## 5. The first dog

| # | Step | Page |
|---|------|------|
| 15 | Create a **K9 Profile** with a 15-digit microchip number | [K9 profile lifecycle](../workflows/k9-profile-lifecycle.md) |
| 16 | Submit a Primary **K9 Handler Assignment** | [Handler assignment and kennels](../workflows/handler-assignment-and-kennels.md) |
| 17 | Add a **Certification** per specialization | [Training and certification](../workflows/training-programs-and-certification.md) |
| 18 | Record a **K9 Weight Log** and a **K9 Medical Record** | [Health and veterinary records](../workflows/health-welfare-and-veterinary-records.md) |
| 19 | Create a **K9 Diet Plan** and log a **Feeding Log** against a warehouse | [Logistics and feeding](../workflows/logistics-and-feeding.md) |
| 20 | Log a **K9 Deployment** | [Deployments and readiness](../workflows/deployments-and-readiness.md) |
| 21 | Open the **K9 Unit Readiness** report | [Deployments and readiness](../workflows/deployments-and-readiness.md) |

## 6. Final checks

- Open `/k9sms` ([Frontend access](frontend-access.md)) with a handler account.
- Request the emergency card for the dog and confirm the audit log shows the access ([Security audit and emergency card](../workflows/security-audit-and-emergency-card.md)).
- Open **Error Log** after the first day and look for entries titled `K9 ...`; the scheduled jobs write failures there. See the administration section.
