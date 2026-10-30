---
title: POS Sales by Profile
order: 50
---

The **POS Sales by Profile** report is a pivot table with rows = mode of payment and columns = POS Profile. Each cell shows the total amount collected via that payment method on that profile. A **Total** column and a **Total** footer row summarise the matrix.

It lets managers compare terminal performance and payment-method adoption across all stores at a glance.

## Who uses it

- Regional managers comparing branch performance.
- Finance reconciling per-terminal cash float.
- Operations deciding which terminals need additional payment terminals (card readers, M-Pesa devices).

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **From Date** | Date | ✓ | Start of the period. |
| **To Date** | Date | ✓ | End of the period. |
| **Company** | Link → Company | — | Limits to one legal entity. Also limits which POS Profiles are shown as columns (only profiles belonging to that company are included). |
| **POS Profile** | Link → POS Profile | — | Limits the columns to a single profile. |

Return invoices are excluded (`si.is_return = 0`).

## Columns

The column list is **dynamic** — one column is generated per active (`disabled = 0`), in-scope POS Profile, ordered alphabetically by profile name. The columns are:

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Mode of Payment** | `mode_of_payment` | Data | ERPNext Mode of Payment name. |
| **[Profile Name]** | `profile_0`, `profile_1`, … | Currency | Amount collected via this payment method on this profile. Zero for combinations with no transactions. |
| **Total** | `total` | Currency | Row total across all profiles. |

A **Total** footer row is appended (`is_total_row = 1`) showing per-profile totals and the grand total.

## How numbers are calculated

`get_profiles(filters)` builds the column list from `frappe.get_all("POS Profile", ...)`.

`get_pivot_data(filters, profiles)` runs a single SQL query:

```sql
SELECT sip.mode_of_payment, si.pos_profile, SUM(sip.amount) as amount
FROM `tabSales Invoice Payment` sip
INNER JOIN `tabSales Invoice` si ON si.name = sip.parent
WHERE si.docstatus = 1
  AND si.is_pos = 1
  AND si.is_return = 0
  AND si.posting_date BETWEEN %(from_date)s AND %(to_date)s
  AND si.pos_profile IN %(profiles)s
  [AND si.company = %(company)s]
GROUP BY sip.mode_of_payment, si.pos_profile
```

The result is converted to a nested dict `{mode_of_payment: {pos_profile: amount}}`.

`build_rows(pivot, profiles)` converts the pivot dict to table rows, sorted by row total descending.

## Chart

A **stacked bar chart**: x-axis = POS Profiles, each bar = total for that profile, stacked by mode of payment. Useful for comparing total revenue per terminal and the payment mix on each.

## Report summary (KPI cards)

| Card | Value |
|---|---|
| POS Profiles | Count of profiles in scope |
| Payment Methods Used | Count of distinct modes in the result |
| Total Sales | Grand total (green) |
| Top Profile | Profile with the highest total |
| Top Payment Method | Mode with the highest total across all profiles |

## Screenshot

![POS Sales by Profile](../images/pos-sales-by-profile-01-report.png)

## Known behaviour

If only one POS Profile is active and selected, the report degenerates to a two-column table (Mode of Payment + Total) and the stacked chart has a single bar. This is by design; use [POS Payment Analysis](./pos-payment-analysis.md) for a single-profile breakdown.

## Export and scheduling

Use **Actions → Export**. Schedule via **Auto Email Report**.
