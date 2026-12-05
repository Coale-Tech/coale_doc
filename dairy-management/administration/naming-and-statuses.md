---
title: Naming and statuses
order: 20
---

How documents are numbered and which status values the app sets. Read-only `Status` fields are set by the app, never typed.

## Document numbering

| DocType | Naming | Default pattern / example |
|---|---|---|
| Milk Collection | Naming series | `MCL-.YYYY.-.####` (`MCL-2026-0001`) |
| Milk Settlement | Naming series | `MST-.YYYY.-.####` (`MST-2026-0001`) |
| Milk Processing Record | Naming series | `MPR-.YYYY.-.####` |
| Supplier Advance | Naming series | `ADV-.YYYY.-.####` (`ADV-2026-0001`) |
| Milk Lab Sample | Naming series | `MLS-.YYYY.-.####` |
| Milk Payment Batch | Naming series | `MPB-.YYYY.-.#####` (`MPB-2026-00001`) |
| Cooling Record | Pattern | `COOL-.YYYY.-.####` |
| Collection Center | Field | `center_code` |
| Milk Pricing Plan | Field | `plan_name` |
| Milk Quality Parameter | Field | `parameter_name` |
| Milk Route | Field | `route_code` |
| Milk Supplier Profile | Field | `supplier` (one profile per Supplier) |
| Farm Site | Field | `site_code` |
| Animal | Field | `animal_tag` |
| Breed | Field | `breed_name` |
| Herd | Field | `herd_name` |
| Cooperative Member Profile | Field | `member_no` |
| Dairy Permit | Field | `permit_no` |
| Dairy Settings | Single | none |

Codes (`center_code`, `route_code`, `site_code`, `animal_tag`) are trimmed and upper-cased on save. Change a series in **Customize Form** or **Document Naming Settings**.

## Status values the app sets

| DocType | Values set by the app | When |
|---|---|---|
| Milk Collection | Draft, Submitted, Stock Posted, Cancelled | Draft on creation; Submitted on submit; Stock Posted when a Stock Entry is created; Cancelled on cancel |
| Milk Settlement | Draft, Posted, Paid, Cancelled | Draft until submitted; Posted on submit; Paid when a submitted Payment Entry is linked; Cancelled on cancel |
| Milk Lab Sample | Results Received, Cancelled | On submit and cancel. The initial value is Collected |
| Milk Processing Record | Draft, Completed, Cancelled | Completed on submit |
| Supplier Advance | Draft, Active, Cancelled | Active on submit |
| Dairy Permit | Draft, Active, Expiring Soon, Expired | Recalculated from the dates on save and by the daily job; Suspended is set by hand |
| Cooling Record | Cooling, At Target | At Target when the latest reading reaches the target; Dispatch Ready and Dispatched are set by hand |
| Milk Payment Batch and lines | Draft, Pending | Set on creation; the form shows them read-only |
| Animal | Active (default) | Other values are chosen by hand |

The full option lists of each Status field (for example Quality Reviewed or Closed on a collection, or Validated, Approved and On Hold on a settlement) are in the [reference pages](../reference/README.md); the app does not move documents into the values not listed above.
