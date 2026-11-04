---
title: Translation Failure Log
order: 240
---

The **Translation Failure Log** records which text fields could not be machine-translated between English and French, how often retries failed, and the last error. It supports the automatic translation of [Occurrence](occurrence.md) and [Client Site](client-site.md) text.

> **Not visible in the sandbox:** this DocType is defined in the source but was not installed in the sandbox database, so this page has no screenshot and is written from the source only.

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Reference DocType** | `reference_doctype` | Link |  | DocType of the record whose field failed (`Occurrence` or `Client Site`). |
| **Reference Name** | `reference_name` | Dynamic Link |  | Name of that record. |
| **Field Name** | `field_name` | Data |  | Field that failed: `description`, `resolution_notes` or `special_requirements`. |
| **Retry Count** | `retry_count` | Int |  | Number of failed retries so far. Default 0; the hourly job stops retrying at 3. Default `0`. |
| **Last Error** | `last_error` | Small Text |  | Last error text, cut to 140 characters. |

## Naming, type and linked DocTypes

Random hash (`autoname = hash`). Submittable: no. Track changes: off. Default sort: `modified` DESC.

Random-hash named. Links to the stock **DocType** and, dynamically, to the failing record. Written only by the system; the single permission row is **System Manager**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

No controller class logic. `utils.translation.log_translation_failure(doctype, docname, field, error_message)` creates a record (retry count 0) or, if one exists for the same doctype, name and field, adds 1 to `retry_count` and updates `last_error`. It is called when DeepL returns nothing (`DeepL returned None — API key missing or request failed`) or raises.

`retry_failed_translations` (hourly, see [Scheduled jobs](../administration/scheduled-jobs.md)) re-runs the translation for every log with `retry_count < 3`. A successful retry does not delete the log or change its count, so a log that has been fixed stays in the list and is retried every hour until its count reaches 3 through new failures; a failed retry adds 1 to the count.

The translation needs the `deepl_api_key` site config key (`frappe.conf.deepl_api_key`); without it each attempt is logged here. See [Translation](../administration/translation.md).

## Related pages

- [Occurrence](occurrence.md)
- [Client Site](client-site.md)
- [Translation](../administration/translation.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
