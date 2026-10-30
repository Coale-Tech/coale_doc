---
title: eTIMS Customer
order: 130
---

# eTIMS Customer

Child table behind the **Customer Details** table (`customer_details`) on [eTIMS Code Information](etims-code-information.md). Each row is one taxpayer returned by the **Search Customer** button (`custSearchReq`, KRA endpoint `selectCustomer`). The parent page describes the search itself.

![Customer Details table on eTIMS Code Information](../images/etims-code-information-02-form.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Child table | Yes (`istable: 1`) |
| Parent | eTIMS Code Information, field `customer_details` |
| Track Changes | Yes (has no effect on child tables) |

## Fields

| Label | Fieldname | Type | KRA key | Notes |
|---|---|---|---|---|
| Taxpayer PIN | `taxpayer_pin` | Data (11) | `tin` | In list view |
| Taxpayer Name | `taxpayer_name` | Data (60) | `taxprNm` | In list view |
| Taxpayer Status Code | `taxpayer_status_code` | Data (5) | `taxprSttsCd` | In list view |
| County Name | `county_name` | Data (100) | `prvncNm` | In list view |
| Sub County Name | `sub_county_name` | Data (100) | `dstrtNm` | |
| Tax Locality Name | `tax_locality_name` | Data (100) | `sctrNm` | |
| Location Description | `location_description` | Data (100) | `locDesc` | |

None of the fields is required or read-only.

## Permissions

The JSON has rows for eTIMS Administrator, eTIMS Manager, eTIMS Sales Clerk and eTIMS Auditor. Frappe does not apply DocType permissions to child tables: who can see or edit rows depends on the permissions of eTIMS Code Information.

## Controller behaviour

The child's controller and form script are empty. Rows are added by the parent's customer search:

- a row is added only if no `eTIMS Customer` row with the same `taxpayer_pin` exists anywhere, under any parent;
- the same search also creates an ERPNext Customer with the customer group hard-coded to `Individual`.

> **Unverified:** not exercised (production device).

## Related pages

- [eTIMS Code Information](etims-code-information.md)
