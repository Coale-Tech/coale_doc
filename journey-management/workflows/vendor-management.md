---
title: Vendor Management
order: 100
---

The app keeps a register of vetted suppliers (hotels, transport firms, security companies, medical providers) and a report that shows how often each supplier was used and how many incidents occurred on those journeys.

## Goal

Maintain a list of approved vendors and review their performance once a year.

## Prerequisites

Roles on [Approved Vendor](../reference/approved-vendor.md): **TRM Manager** and **System Manager** (read, write, create, delete), **Security Officer** (read, write, create), **Journey Manager** (read). The report is for **TRM Manager** only.

## Steps

### 1. Register a vendor

**Journey Management → Approved Vendor → Add Approved Vendor** (`/app/approved-vendor/new`). The record is named after **Vendor Name**.

![Approved Vendor form](../images/approved-vendor-01-form.png)

| Field | Notes |
|---|---|
| Vendor Name (required) | Unique; becomes the record name |
| Vendor Type (required) | Accommodation, Transport, Security, Medical, Other |
| Country, City | Where the vendor operates |
| Contact Number, Email, Website, Address | Contact details |
| Rating | Empty, Excellent, Good, Satisfactory, Poor |
| Vetted Date | When the vendor passed your vetting |
| Notes | Rich text |
| Active | Default ticked. The report only lists active vendors |

![Approved Vendor list](../images/approved-vendor-03-list.png)

### 2. Use the vendor on a journey

Only **accommodation** is connected to the register: in the Journey Plan's **Accommodation** table, type the vendor's name exactly as it is spelled in the register into **Provider**. The field is free text, not a link. Transport legs have a *Carrier* text field that is not matched to the register.

### 3. Review performance

Open the report [Vendor Performance](../reports/vendor-performance.md) (`/app/query-report/Vendor Performance`), filter by Vendor Type or Minimum Journeys.

![Vendor Performance report](../images/vendor-performance-01-report.png)

Read the numbers with these limits in mind: vendors that are not accommodation always show 0 journeys; spelling differences hide usage; the incident count attributes every incident on a journey to every accommodation vendor of that journey, and counts draft and cancelled incidents too.

### 4. Retire a vendor

Untick **Active**. The vendor disappears from the report; existing journeys keep the text.

## What happens in the background

Nothing: `ApprovedVendor` has no controller logic and no hook uses the register. It is a lookup list and a report source.

## Verify

Add a vendor, set its name as the Provider on an accommodation row of a journey, and run the report: *Total Journeys Used* increases by one.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Vendor shows 0 journeys although it was used | Spelling differs, or the use is not in Accommodation | Match the name; only accommodation is counted |
| Save refused because the name exists | Name already exists | Use a different name or edit the existing record |
| Report not visible | Report is for TRM Manager | Add the role |

## Related pages

- [Reference index](../reference/README.md)
- [Approved Vendor](../reference/approved-vendor.md) · [Accommodation](../reference/accommodation.md)
- [Vendor Performance](../reports/vendor-performance.md)
