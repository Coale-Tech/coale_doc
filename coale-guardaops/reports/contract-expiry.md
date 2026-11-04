---
title: Contract Expiry
order: 20
---

**Contract Expiry** lists active Client Sites whose contract end date falls within a number of days from today, soonest first, including contracts that have already passed their end date. It is the renewal worklist for account managers.

It is a Script Report on [Client Site](../reference/client-site.md) (`ref_doctype` is Client Site) and is pinned on the **GuardForce Operations** workspace under *Reports*.

## Who uses it

- Account and operations managers planning contract renewals.
- Country managers and regional directors reviewing contract risk across sites.

Access is granted to **GuardForce Ops Manager**, **GuardForce Country Manager**, **GuardForce Regional Director** and **GuardForce Admin** (from `contract_expiry.json`, `roles`).

## Filters

| Filter | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Days Threshold** | `days_threshold` | Int | No | `90` | Show contracts whose end date is on or before today plus this many days. Help text in the form: "Show contracts expiring within this many days". An empty value or `0` is treated as `90` (`filters.get("days_threshold") or 90`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Client Site** | `client_site` | Link → Client Site | The site (its name is the site name). |
| **Customer** | `customer` | Link → Customer | The customer the site is contracted to. |
| **Contract End** | `contract_end_date` | Date | `Client Site.contract_end_date`. |
| **Days Remaining** | `days_remaining` | Int | Contract end date minus today, in days. **Negative when the contract has already ended.** |
| **Contract Value** | `contract_value` | Currency | `Client Site.contract_value`. |

There is no total row.

## How numbers are calculated

The report reads `tabClient Site` directly:

```sql
WHERE status = 'Active'
  AND contract_end_date IS NOT NULL
  AND contract_end_date <= DATE_ADD(CURDATE(), INTERVAL <threshold> DAY)
ORDER BY contract_end_date ASC
```

`Days Remaining` is then computed per row in Python as `date_diff(contract_end_date, today())`.

Consequences:

- **Expired contracts stay on the list.** There is no lower bound on the end date, so a site whose contract ended 35 days ago shows `-35`. The list only shrinks when someone sets the site's **Status** to Suspended or Closed or extends the end date.
- **It filters on the site's `status` field, not on `contract_status`.** The `contract_status` field (Active, Expiring, Expired) is a stored value that the Client Site controller recomputes only when the site is saved (Expiring means 90 days or fewer remaining). This report ignores it and always uses the live dates, so it is never stale.
- Sites without a contract end date never appear.

## Screenshot

![Contract Expiry report with a 90 day threshold showing three sites](../images/contract-expiry-01-report.png)

With the default threshold of 90 on 4 November 2026 the sandbox shows three sites: one that expired 35 days ago (`-35`, end date 30-09-2026), one that expires in 26 days (30-11-2026) and one in 88 days (31-01-2027). The contract values are shown in the site currency.

## Export and scheduling

Use **Menu → Export** for Excel or CSV. For a weekly e-mail to account managers create an **Auto Email Report** on this report and set `days_threshold` in its filters. The report is not a Prepared Report.

## Related

- [Client Site](../reference/client-site.md) (contract fields and the automatic `contract_status`)
- [Reports overview](README.md)
