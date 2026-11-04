---
title: K9 Equipment Item
order: 70
---

Child table on [K9 Training Program Session](k9-training-program-session.md): equipment needed for the session.

**Module:** K9 Training. **Kind:** child table.

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

Title field: `equipment`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Equipment** | `equipment` | Data | v |  |  | List view. |
| **Quantity** | `quantity` | Int |  | 1 |  | List view. |
| **Notes** | `notes` | Text |  |  |  |  |

## Permissions

No permission rows are defined in the DocType JSON (child table: access follows the parent document).

Used as a child table in: [K9 Training Program Session](k9-training-program-session.md).

## Behaviour

- No controller logic.

## Related pages

- [K9 Training Program Session](k9-training-program-session.md)
- [Reference index](README.md)
