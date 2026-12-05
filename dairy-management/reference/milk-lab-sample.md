---
title: Milk Lab Sample
order: 100
---

A laboratory sample with a table of test results. The controller marks each result Pass or Fail against the parameter's range and sets an overall result.

**Module:** Collection and Quality. **Kind:** submittable.

![Milk Lab Sample list](../images/milk-lab-sample-02-list.png)

![Submitted Milk Lab Sample](../images/milk-lab-sample-01-form.png)

## Naming

Naming series (`naming_series` field, hidden), default `MLS-.YYYY.-.####`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Data |  | MLS-.YYYY.-.#### |  | Hidden. |
| **Sample Type** | `sample_type` | Select | v |  | Individual Supplier, Composite Route, Tanker, Product | List view. |
| **Source Collection** | `source_collection` | Link |  |  | -> Milk Collection |  |
| **Source Supplier Profile** | `source_supplier_profile` | Link |  |  | -> Milk Supplier Profile |  |
| **Collection Center** | `collection_center` | Link | v |  | -> Collection Center | List view. |
| **Company** | `company` | Link | v |  | -> Company |  |
| **Sample Date** | `sample_date` | Date | v | Today |  | List view. |
| **Sample Time** | `sample_time` | Time |  |  |  |  |
| **Lab Received Date** | `lab_received_date` | Date |  |  |  |  |
| **Analyst** | `analyst` | Link |  |  | -> Employee |  |

### Test Results

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Tests** | `tests` | Table |  |  | -> Milk Lab Test |  |

### Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Overall Result** | `overall_result` | Select |  | Pending | Pending, Pass, Fail | Read-only. List view. |
| **Status** | `status` | Select |  | Collected | Collected, In Transit, At Lab, Results Received, Closed, Cancelled | Read-only. |
| **Remarks** | `remarks` | Small Text |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> Milk Lab Sample | Read-only. |

## Child table: Milk Lab Test

Rows of the `tests` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Test Parameter** | `test_parameter` | Link | v |  | -> Milk Quality Parameter | List view. |
| **Method** | `method` | Data |  |  |  | Fetched from `test_parameter.test_method`. |
| **Result Value** | `result_value` | Float |  |  |  | List view. |
| **Unit** | `unit` | Data |  |  |  | Read-only. Fetched from `test_parameter.unit`. |
| **Min Acceptable** | `min_acceptable` | Float |  |  |  | Fetched from `test_parameter.kebs_min`. |
| **Max Acceptable** | `max_acceptable` | Float |  |  |  | Fetched from `test_parameter.kebs_max`. |
| **Result** | `result_status` | Select |  |  | Pass, Fail, Borderline | Read-only. List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy System Manager | v | v | v | v | v | v | v | v | v | v |
| Quality Lab User | v | v | v |  | v |  |  |  |  |  |
| Dairy Operations Manager | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [Milk Collection](milk-collection.md): via `source_collection`
- [Milk Supplier Profile](milk-supplier-profile.md): via `source_supplier_profile`
- [Collection Center](collection-center.md): via `collection_center`
- `Company` (stock Frappe/ERPNext DocType): via `company`
- `Employee` (stock Frappe/ERPNext DocType): via `analyst`
- [Milk Quality Parameter](milk-quality-parameter.md): via `test_parameter`

## Behaviour

- `validate()` evaluates every test row: an empty result clears the row status; otherwise a value below `Min Acceptable` or above `Max Acceptable` is Fail and anything else Pass. A limit of 0 or empty is ignored.
- Overall result: Pending when there are no rows or any result is missing; Fail when any row fails; otherwise Pass.
- `on_submit()` sets `Status` to Results Received; `on_cancel()` sets Cancelled.
- The sample does not change the quality grade or rate of a [Milk Collection](milk-collection.md); grading happens on the collection line.

## Related pages

- [Laboratory samples](../workflows/lab-samples.md)
