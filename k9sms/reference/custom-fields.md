---
title: Custom fields
order: 450
---

K9SMS adds very little to stock DocTypes. This page lists everything found in the app source and on the sandbox site; a sandbox query returned no other Custom Field with `k9` in its fieldname and none belonging to a K9 module.

## System Settings

Declared by the migration script `k9sms/k9_logistics/doctype/k9_feeding_log/migrate_stock_entry_improvements.py` (idempotent: it uses `create_custom_fields(..., ignore_duplicate=True)`).

| Field label | Fieldname | Type | Default | Inserted after | Used by |
|---|---|---|---|---|---|
| K9 Stock Entry Settings | `k9_stock_entry_max_retries_section` | Section Break | | `email_link_expiry` | Layout only. Not present on the sandbox. |
| K9 Stock Entry Max Retries | `k9_stock_entry_max_retries` | Int | 3 | the section above (sandbox: `email_link_expiry`) | [K9 Feeding Log](./k9-feeding-log.md): number of attempts to create the Stock Entry. |
| K9 Stock Entry Retry Delay (seconds) | `k9_stock_entry_retry_delay` | Int | 2 | `k9_stock_entry_max_retries` | [K9 Feeding Log](./k9-feeding-log.md): wait between attempts. |

## K9 Feeding Log

The same script also declares definitions for `K9 Feeding Log` (`stock_entry_mandatory`, `stock_entry_created`, `stock_entry_creation_failed`, `stock_entry_error_message`). These fields are also part of the DocType JSON shipped with the app, so they appear in the [K9 Feeding Log](./k9-feeding-log.md) field table and no Custom Field record exists for them.

## A setting the app reads but does not create

`K9 Handler Assignment.get_max_k9s_per_handler()` reads `k9_max_per_handler` from the stock `System Settings` DocType. No code or fixture in the app defines that field, so the read fails silently (it sits inside a bare `try/except`) and the fallback limit of 3 K9s per handler applies unless a site administrator adds an Int Custom Field named `k9_max_per_handler` to System Settings. See [K9 Handler Assignment](./k9-handler-assignment.md).

## Roles

Nine roles are created by the patch `k9sms.patches.create_k9_roles` and the `role.json` fixture; see [Roles and permissions](../getting-started/roles-and-permissions.md).

## Related pages

- [Reference index](./README.md)
- [Workflows and fixtures](../administration/workflows-and-fixtures.md)
