---
title: Petty Cash Replenishment Request
order: 220
---

A Petty Cash Replenishment Request asks Accounts for money to top up the petty cash box. It records the company, the petty cash account, the balance at the time of the request, the amount requested and the reason, and it moves through the statuses Draft, Pending Approval, Approved, Rejected and Completed. Requests are entered in Desk at `/desk/petty-cash-replenishment-request`. Cash that is topped up directly from the petty cash page (the **Replenish Cash** action) is described in [Petty cash](../workflows/petty-cash.md); the limits that govern a request are in [Petty Cash Settings](petty-cash-settings.md) and [Hotel Settings](hotel-settings.md).

![New Petty Cash Replenishment Request form with posting date, company, petty cash account and requested amount](../images/petty-cash-replenishment-request-01-new.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Option `PCR-.YYYY.-.#####`. |
| Posting Date | `posting_date` | Date | Yes | Default `Today`. Shown in the list. |
| Company | `company` | Link | Yes | Company of the petty cash account. Remembers the last selected value. Link to **Company**. |
| Petty Cash Account | `petty_cash_account` | Link | Yes | The account to top up. Link to **Account**. |
| Current Balance | `current_balance` | Currency | No | Read-only. Calculated on save from the General Ledger balance of the petty cash account for the company. |
| Requested Amount | `requested_amount` | Currency | Yes | Amount asked for. Shown in the list. |
| Reason for Replenishment | `reason` | Small Text | No | Free text. |
| Status | `status` | Select | No | Read-only. Options: `Draft`, `Pending Approval`, `Approved`, `Rejected`, `Completed`. Default `Draft`. Shown in the list. |
| Approved By | `approved_by` | Link | No | Read-only. Link to **User**. |
| Approved Date | `approved_date` | Date | No | Read-only. |
| Journal Entry | `journal_entry` | Link | No | Read-only. The Journal Entry that moved the cash. Link to **Journal Entry**. |
| Amended From | `amended_from` | Link | No | Read-only. Link to **Petty Cash Replenishment Request**. |

## Naming, structure and links

Module `hoteli`. Naming: by the **Series** field (`PCR-.YYYY.-.#####`). Submittable. Track changes is on (version history). Title field `naming_series`. Default sort `modified` DESC. Links to: **Company**, **Account**, **User**, **Journal Entry**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Accounts Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Cashier | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

The Submit permission is not part of the shipped permission set; grant it with the Role Permissions Manager to the roles that submit requests.

## Controller behaviour

`petty_cash_replenishment_request.py` runs these checks on save (`validate`):

- **Current Balance** is set from the non-cancelled General Ledger entries on **Petty Cash Account** for **Company** (debits minus credits).
- `Current petty cash balance is sufficient. No replenishment needed.` when the current balance is at or above **Petty Cash Replenishment Threshold** in [Hotel Settings](hotel-settings.md) (5,000 by default). A request can be saved only while the balance is below that amount.

**On submit (`on_submit`)**

- **Status** becomes `Pending Approval`.

**After submit (`on_update_after_submit`)**

- When the status is `Approved` and no Journal Entry is linked, the controller creates and submits a Journal Entry that debits the petty cash account and credits the company's default cash account (or the first account of type Cash) for the requested amount, with the remark `Petty Cash Replenishment - {name}`. It then links the entry and sets the status to `Completed`.

There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Petty cash](../workflows/petty-cash.md), [Petty Cash Settings](petty-cash-settings.md), [Hotel Settings](hotel-settings.md).
