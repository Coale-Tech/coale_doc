---
title: Error messages
order: 50
---

Messages raised by the app, verbatim, grouped by source. Braces are substituted at run time.

## K9 Profile

| Message | Cause | Fix |
|---|---|---|
| `Microchip ID must be exactly 15 digits (ISO 11784/11785 format)` | `microchip_id` not 15 digits. | Enter digits only. |
| `This Microchip ID is already registered to another K9` | Duplicate microchip. | Find the existing profile. |
| `Date Acquired cannot be before Date of Birth` | Dates inconsistent. | Correct the dates. |
| `Reason is required when changing status to '{status}'. Please provide a reason in the Status History tab.` | Status set to Medical Leave, Light Duty, Retired, Deceased or Transferred without `status_change_reason`. | Fill the reason. |
| `Not permitted` | `get_k9_status_history` without read permission. | Grant read on K9 Profile. |

## Handler assignment

| Message (heading) | Cause |
|---|---|
| `From Date is mandatory` | Empty from date. |
| `From Date cannot be in the future. For future assignments, please create a draft and submit on the assignment date.` | Future-dated submission. |
| `To Date cannot be before From Date` | Reversed dates. |
| `Primary Assignment Overlap Detected` | Another submitted Primary assignment overlaps the dates. |
| `Assignment Conflict` | Same non-primary type overlaps. |
| `Handler Capacity Exceeded` | Handler already at the maximum active Primary assignments (default 3). |
| `K9 Not Eligible for Assignment` | K9 is Retired, Deceased or Transferred. |
| `Active Assignment Exists` | Ongoing Primary assignment without an end date. |
| `Failed to update K9 Profile: {error}` / `Failed to revert K9 Profile: {error}` | Profile update on submit/cancel failed. |

## Health, logistics, operations, training

| Message | Source |
|---|---|
| `To Date cannot be before From Date` | K9 Medical Leave. |
| `K9 is on Medical Leave and cannot be deployed. Please create a new deployment after medical clearance.` / `K9 is Retired and cannot be deployed.` / `K9 is Deceased and cannot be deployed.` | K9 Deployment readiness guard (`validate`). |
| `K9 is not available for deployment` | `start_deployment` API when status is not Active or Light Duty. |
| `Incident Date cannot be in the future` | K9 Incident Report. |
| `Expiry date cannot be before certification date` | K9 Certification. |
| `End date cannot be before start date`; `There is already an active diet plan for this K9 that overlaps with this period: {0} ({1} to {2})` | K9 Diet Plan. |
| `Feeding date cannot be in the future`; `Actual amount must be greater than zero` | K9 Feeding Log. |
| `Company not set in defaults. Please configure Company in System Settings.` | Feeding Log item/stock creation. |
| `Feeding Log must be submitted before retrying stock entry creation` | `retry_stock_entry_creation`. |
| `Item name is required` | `item_creation_utils`. |
| `A monthly training record already exists for {0} in {1} {2}.` | K9 Monthly Training Record uniqueness. |
| `K9 {0} is enrolled more than once in this program.`; `Cannot enroll {0} with status {1}. Please check K9 Profile.` | K9 Training Program. |
| `Cannot submit training log for K9 with status {status}. ...` | `validate_k9_status_for_training` hook on K9 Training Log submit. |
| `Report Period End must be after Report Period Start` | K9 Training Compliance Report. |
| `{0} must be a positive number`; `Invalid email address: {0}` | K9 System Settings. |
| `Please select a K9 Profile to generate court pack` | K9 Court Pack Generator. |
| `Not permitted` | Program status update, enrolment and template duplication without the needed permission. |

## API and security

| Message | Cause |
|---|---|
| `Rate limit exceeded. Please try again later.` | See [Frontend APIs](./frontend-apis.md). |
| `Authentication required. Please log in.` / `Guest access is not permitted for this endpoint.` | Not logged in. |
| `You do not have permission to access mobile endpoints.` | Role missing. |
| `Required field missing: {field}` / `Field {field} exceeds maximum length of {n}` / `Field {field} must be at least {n}` / `Field {field} must be at most {n}` / `Field {field} must be a valid date` / `Field {field} must be one of: ...` / `Invalid value for field {field}` | Input schema validation. |
| `Invalid JSON format in request data` | Body not JSON. |
| `K9 ID is required`, `K9 not found` | Emergency card. |
| `You do not have permission to access this K9 Profile` | `validate_k9_access`. |
| `You do not have permission to access this resource` / `Document not found or access denied` | `check_document_permission`. |

## Related pages

- [Troubleshooting](./troubleshooting.md)
- [Administration index](./README.md)
