---
title: Waiter Secret Key
order: 350
---

A Waiter Secret Key identifies one waiter at the restaurant POS. The POS asks for a personal six-digit key before an order is sent to the kitchen, so the order is tied to the waiter who took it whichever user is signed in to the POS. The waiter whose key was entered is recorded on the order, on the table and on the kitchen tickets, and appears in the waiter figures of the restaurant analytics. A manager creates one record per waiter. See [Restaurant POS](../workflows/restaurant-pos.md).

**Open it:** search for **Waiter Secret Key** in the Desk search bar, or go to `/desk/waiter-secret-key`.

![Waiter Secret Key list with waiter name and enabled status](../images/waiter-secret-key-01-list.png)

![Waiter Secret Key form showing the masked secret key, the Enabled box and the Linked User field](../images/waiter-secret-key-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Waiter Name | `waiter_name` | Data | Yes | Unique. It is also the name of the record. The POS shows it in the welcome message and records it on each order. |
| Secret Key | `secret_key` | Password | Yes | The waiter's key. It is stored encrypted and shown as dots. The POS key pad accepts exactly 6 digits, so use a key of 6 digits. Two waiters cannot have the same key. |
| Enabled | `enabled` | Check | No | Default `1`. A waiter whose record is not enabled cannot authenticate. Clear it for a waiter who has left instead of deleting the record, so past orders keep their waiter. |
| Linked User | `user` | Link | No | Link to **User**. Optional. Returned to the POS with the waiter's name when the key is accepted. |

## Naming, structure and links

Module `hoteli`. Naming: `field:waiter_name`, so the record is named after the waiter and renaming is allowed. Track changes is on (version history). Default sort `modified` DESC. Links to: **User**. The Sales Invoice field **Waiter** (`custom_waiter`) is a link to this DocType.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

**On save (`validate`)**

- `This secret key is already used by another waiter` (message title **Duplicate Secret Key**): the key matches the key of another waiter. The keys are compared after decryption, and the check is skipped when the form is saved without changing the key.
- `Waiter name '{0}' already exists`: another record has the same **Waiter Name**.

**Checking a key at the POS (`verify_waiter_secret_key`)**

The POS key pad calls this method with the six digits typed. It returns the waiter name and the linked user when the key matches an enabled waiter, and one of these messages otherwise:

| Message | Cause |
|---|---|
| `Secret key is required` | No key was sent. |
| `Invalid secret key. Please try again.` | No enabled waiter has this key. Each wrong key counts as one failure. |
| `Too many failed attempts. Try again in 15 minutes.` | Five wrong keys were entered from the same user and computer. Further attempts are refused until 15 minutes pass without another wrong key. A correct key clears the count. |
| `An error occurred during verification` | An unexpected server error; it is written to the Error Log. |

The key pad itself shows `Please enter a 6-digit secret key` until six digits are entered.

## Related pages

- [Restaurant POS](../workflows/restaurant-pos.md), [Restaurant and kitchen analytics](../reports/restaurant-and-kitchen-analytics.md).
- [Restaurant Settings](restaurant-settings.md), [Restaurant Table](restaurant-table.md), [Kitchen Bar Order](kitchen-bar-order.md).
