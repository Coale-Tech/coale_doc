---
title: User Warehouse Assignment
order: 340
---

A User Warehouse Assignment ties one user to the warehouse they manage. Store managers and stock managers who hold no wider purchasing, restaurant or system role see only the assigned warehouse in the stock reconciliation list and when they create a reconciliation. Create one record per store user at `/desk/user-warehouse-assignment`.

![User Warehouse Assignment list showing an enabled assignment of a user to the kitchen store](../images/user-warehouse-assignment-01-list.png)

![User Warehouse Assignment form with user, assigned warehouse, Is Store Manager and Enabled ticked](../images/user-warehouse-assignment-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| User | `user` | Link | Yes | The store user. Unique: a user has one assignment record. Link to **User**. Title of the record. |
| Assigned Warehouse | `warehouse` | Link | Yes | The warehouse the user is responsible for. Link to **Warehouse**. |
| Is Store Manager | `is_store_manager` | Check | No | User has store manager responsibilities for this warehouse. Default `1`. |
| Enabled | `enabled` | Check | No | Default `1`. Only enabled assignments are used. |

## Naming, structure and links

Module `hoteli`. Naming: `format:{user}-{warehouse}`. Track changes is on (version history). Title field `user`. Renaming is allowed. Links to: **User**, **Warehouse**.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |
| Purchase Manager | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes |  |  |  |

## Controller behaviour

`user_warehouse_assignment.py` checks the record on save (`validate`). When **Enabled** is ticked it looks for another enabled assignment of the same user and stops with:

`User {user} already has an active warehouse assignment. Please disable the existing assignment first.`

Untick **Enabled** on the old record before creating a new assignment for the user.

How the assignment is used by the stock screens:

- A user with the Store Manager or Stock Manager role who is not also a Purchase Manager, System Manager or Restaurant Manager sees only the assigned warehouse in the stock reconciliation list and statistics.
- A store manager with no enabled assignment sees an empty list.
- Creating a stock reconciliation for another warehouse is refused with `You can only create reconciliations for your assigned warehouse`.
- Users with a Purchase Manager, System Manager or Restaurant Manager role see all warehouses.

There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Chef Settings](chef-settings.md), [Chef dashboard and production](../workflows/chef-dashboard-and-production.md), [Negative Stock Report](../reports/negative-stock-report.md).
