---
title: Audit Doctype Catalog
order: 500
---

The Audit Doctype Catalog lists the DocTypes that Mkaguzi knows how to audit, with an audit category, a risk level, the triggers, fields and rules to apply, and when the entry was last discovered. Audit managers curate it and the discovery engine can fill it automatically from the installed DocTypes. It is the configuration side of the audit trail and of the integrity check named Doctype Catalog Completeness.

**Module:** Mkaguzi. **Kind:** tracks changes.

![Audit Doctype Catalog list view with a sample record](../images/audit-doctype-catalog-01-list.png)

![Audit Doctype Catalog form, Details tab with sample data](../images/audit-doctype-catalog-02-form.png)

## Naming

Naming rule `default`.

Title field: `doctype_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **DocType Name** | `doctype_name` | Data | v |  |  | Must be an installed DocType; also the title field. List view. |
| **Module** | `module` | Link | v |  | -> `Module Def` | Link to Module Def; refreshed by discovery. |
| **Description** | `description` | Text |  |  |  |  |
| **Audit Category** | `audit_category` | Select | v |  | `Financial`, `HR`, `Inventory`, `Procurement`, `Access`, `General` | Financial, HR, Inventory, Procurement, Access or General. |
| **Risk Level** | `risk_level` | Select | v |  | `Low`, `Medium`, `High`, `Critical` | Required; discovery writes High or Low. |
| **Is Active** | `is_active` | Check |  | `1` |  | Default on. |
| **Auto Discover** | `auto_discover` | Check |  | `1` |  | Default on; when on, the entry may have no triggers. |
| **Last Discovered** | `last_discovered` | Datetime |  |  |  | Read-only; set by discovery and again after each save. Read-only. |
| **Audit Triggers** | `audit_triggers` | Table |  |  | -> `Audit Trigger` (child table) |  |

### Audit Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Fields to Audit** | `fields_to_audit` | Table |  |  | -> `Audit Field` (child table) |  |
| **Audit Rules** | `audit_rules` | Table |  |  | -> `Audit Rule` (child table) |  |

### Change Log

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Change Log** | `change_log` | Text |  |  |  | Read-only; one line is appended per save. Read-only. |
| **Schema Version** | `schema_version` | Int |  | `1` |  | Read-only; default 1. Read-only. |
| **Last Synced** | `last_synced` | Datetime |  |  |  | Read-only; informational. Read-only. |
| **Field Mapping** | `field_mapping` | Long Text |  |  |  | Read-only; informational. Read-only. Hidden. |
| **Relationships** | `relationships` | Long Text |  |  |  | Read-only; informational. Read-only. Hidden. |

## Child tables

### Audit Trigger

Child table in field `audit_triggers` (**Audit Triggers**).

Child table of Audit Doctype Catalog (field Audit Triggers). Each row names a document event for the catalogued DocType, an optional condition, and a priority.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Trigger Type** | `trigger_type` | Select | v |  | `on_update`, `on_submit`, `on_cancel`, `on_trash`, `validate`, `before_save`, `after_insert` | One of on_update, on_submit, on_cancel, on_trash, validate, before_save, after_insert. |
| **Trigger Condition** | `trigger_condition` | Data |  |  |  | Optional condition text; discovery leaves it empty. |
| **Priority** | `priority` | Int |  | `1` |  |  |
| **Is Active** | `is_active` | Check |  | `1` |  |  |

- The parent requires at least one trigger row when Auto Discover is off (`At least one audit trigger must be defined`).
- The Audit Triggers Configuration integrity check counts active rows whose Trigger Condition is empty.

### Audit Field

Child table in field `fields_to_audit` (**Fields to Audit**).

Child table of Audit Doctype Catalog (field Fields To Audit). Each row names one field of the catalogued DocType, marks whether it is sensitive, and sets how often it is audited and its risk level.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Field Name** | `field_name` | Data | v |  |  |  |
| **Field Label** | `field_label` | Data |  |  |  |  |
| **Field Type** | `field_type` | Data |  |  |  |  |
| **Is Sensitive** | `is_sensitive` | Check |  |  |  |  |
| **Audit Frequency** | `audit_frequency` | Select |  | `Every Change` | `Every Change`, `Daily`, `Weekly`, `Monthly`, `Quarterly`, `Annually` |  |
| **Risk Level** | `risk_level` | Select |  | `Medium` | `Low`, `Medium`, `High`, `Critical` |  |

### Audit Rule

Child table in field `audit_rules` (**Audit Rules**).

Child table of Audit Doctype Catalog (field Audit Rules). Each row is a rule with a type, a condition text, an action and a severity.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Rule Name** | `rule_name` | Data | v |  |  |  |
| **Rule Type** | `rule_type` | Select | v |  | `Validation`, `Threshold`, `Pattern`, `Relationship`, `Custom` |  |
| **Condition** | `condition` | Text | v |  |  | Free text; required; the app stores it and does not evaluate it. |
| **Action** | `action` | Select |  | `Log` | `Alert`, `Block`, `Log`, `Escalate`, `Ignore` | Options Alert, Block, Log, Escalate and Ignore; default Log; informational. |
| **Severity** | `severity` | Select |  | `Medium` | `Low`, `Medium`, `High`, `Critical` |  |
| **Is Active** | `is_active` | Check |  | `1` |  |  |

- The parent's validation requires Rule Type and Condition on every row (`All audit rules must have a type and condition`).
- The Audit Rules Validation integrity check counts active rows whose Condition is empty.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Auditor | v | v | v | v | v | v | v |
| Accounts User | v |  |  |  |  |  |  |
| HR User | v |  |  |  |  |  |  |

## Linked DocTypes

- `Module Def` (stock Frappe/ERPNext DocType): via `module`

## Behaviour

- Naming: the DocType JSON sets no naming rule, so each entry gets a generated hash name; the title shown in lists is DocType Name.
- Validation: `DocType '{0}' does not exist` is thrown when DocType Name is not an installed DocType.
- Validation: `At least one audit trigger must be defined` is thrown when Audit Triggers is empty and Auto Discover is off.
- Validation: `All audit rules must have a type and condition` is thrown when any row of Audit Rules lacks Rule Type or Condition.
- On every save a line `{now}: Updated by {user}` is appended to Change Log, and after the save Last Discovered is set to the current time.
- Whitelisted `get_catalog_summary()` needs read permission (`Not permitted`) and returns `total_active`, `total_inactive`, and counts by `categories` and `risk_levels` for active entries.
- Discovery: `mkaguzi.integration.discovery.discover_doctypes` (needs write permission, otherwise `Not permitted`) runs the Module Discovery Engine over every non-child DocType except Audit Doctype Catalog itself and publishes progress. For each DocType it creates a catalog entry only if one does not already exist; existing entries only get Module and Last Discovered refreshed, so manual settings are kept.
- A discovered entry gets: Audit Category from a fixed DocType map, then from the module (Accounts to Financial, HR to HR, Stock to Inventory, Buying to Procurement), and names containing User, Role or Permission to Access; categories outside Financial, HR, Inventory, Procurement and Access are stored as General. Risk Level is High when any risk factor is found (high-risk DocType, financial amount fields, access control, submittable, workflow) and Low otherwise. Is Active is on when the category is Financial, Payroll or Access, or the DocType is submittable or has critical fields.
- Discovered triggers are after_insert and on_update for every DocType; on_submit and on_cancel for submittable DocTypes; validate for Journal Entry, Payment Entry and Salary Slip; before_save for User and Role. Critical fields are those named like amount, total, grand_total, debit, credit, balance, salary, basic, gross_pay, net_pay, quantity, rate, price, valuation_rate, user, owner, modified_by, role or permission, or of type Currency, Float, Int, Percent, Date or Datetime, or required or unique.
- Catalog rows are not what decides which documents produce Audit Trail Entries: that list is fixed in `hooks.py`. The catalog and its triggers are configuration and reporting data.
- Integrity checks read this table: Doctype Catalog Completeness counts entries whose DocType Name is empty, Audit Triggers Configuration counts active trigger rows with an empty Trigger Condition, and Audit Rules Validation counts active rule rows with an empty Condition.
- `get_discovery_stats` and `enable_audit_for_doctype(doctype_name, enable=1)` in the discovery module read and write a field named `is_audit_enabled`; the DocType defines the switch as Is Active. > **Unverified:** whether these two helpers are used by any form button.

## Related pages

- [Reference index](README.md)
