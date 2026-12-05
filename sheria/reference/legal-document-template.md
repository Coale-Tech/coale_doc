---
title: Legal Document Template
order: 230
---

A **Legal Document Template** is a letter or agreement with `{field_name}` placeholders that Sheria fills in from a Legal Case (or any other record) to produce a ready document. Installation adds two templates: *Standard Engagement Letter* and *General Power of Attorney*. Only Legal Admin and System Manager can edit templates.

![Legal Document Template form](../images/legal-document-template-01-form.png)

## Writing a template

1. Write the text in **Template Content**. Put a placeholder in braces wherever a value belongs, for example `{client}` or `{expected_fee}`.
2. List each placeholder in the **Merge Fields** table: *Field Name* (the word inside the braces), *Field Label*, *Field Type* (Text, Currency or Date), *Field Source* (a DocType such as *Legal Case*, whose field of that name supplies the value, or *Manual Entry*), *Is Required* and *Default Value*.
3. Save. If the text uses a placeholder that is not in the table, an orange message lists it: `Template uses undefined merge fields: … Please add them to the Merge Fields table or they will be left blank.`

Three placeholders are always available: `current_date`, `company_name` and `law_firm_address`.

## Generating a document

On a case choose **Create > Generate Document** and pick an active template.

![Generate Legal Document dialog](../images/matter-lifecycle-09-generate-document-dialog.png)

Sheria replaces each placeholder, leaves unknown ones blank, formats Currency fields as `1,234.00` and Date fields in the site date format, and attaches a private HTML file named `<template name> - <case>.html` to the case. You need read access to the template and to the case, and write access to the case. The method behind the button is `generate_document(template_name, reference_doctype, reference_name, merge_data)`; see the [API reference](../administration/api-reference.md).

## Triggers

*Trigger Event* (Lead Created, Opportunity Converted, Case Created, Manual) and *Auto Generate* are stored on the template as a record of its intended use. No scheduled job or hook reads them, so Sheria does not generate documents automatically: always use **Create > Generate Document**.

The **AI > Run AI Review** button on a template asks the configured AI provider to review the wording; the result is a draft for a lawyer to read.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Template Name | `template_name` | Data | Yes |  |
| Document Type | `document_type` | Select |  | Options: `Engagement Letter`, `Retainer Agreement`, `Power of Attorney`, `Affidavit`, `Petition`, `Contract`, `Correspondence`. |
| Practice Area | `practice_area` | Link |  | Links to `Practice Area`. |
| Is Active | `is_active` | Check |  | Default: `1`. |
| Template Content | `template_content` | Text Editor |  |  |
| Merge Fields | `merge_fields` | Table |  | Links to `Legal Document Merge Field`. |
| Output Format | `output_format` | Select |  | Options: `PDF`, `HTML`. Default: `PDF`. |
| Auto Generate | `auto_generate` | Check |  |  |
| Trigger Event | `trigger_event` | Select |  | Options: `Lead Created`, `Opportunity Converted`, `Case Created`, `Manual`. |
| AI Review Status | `ai_review_status` | Select |  | Options: `Pending`, `Reviewed`, `Failed`. Read-only. |
| AI Model Used | `ai_model_used` | Data |  | Read-only. |
| AI Reviewed On | `ai_reviewed_on` | Datetime |  | Read-only. |
| AI Summary | `ai_summary` | Small Text |  | Read-only. |
| AI Risk Flags | `ai_risk_flags` | Small Text |  | Read-only. |
| AI Missing Clauses | `ai_missing_clauses` | Small Text |  | Read-only. |
| AI Suggested Improvements | `ai_suggested_improvements` | Small Text |  | Read-only. |
| AI Review Notes (raw) | `ai_review_notes` | Text Editor |  | Read-only. |

## Naming and type

- DocType: `Legal Document Template` (module Client Services), standard.
- Naming: `field:template_name`.
- Linked DocTypes: `Practice Area`, `Legal Document Merge Field`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |

## Child table: Legal Document Merge Field

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Field Name | `field_name` | Data | Yes |  |
| Field Label | `field_label` | Data |  |  |
| Field Type | `field_type` | Select |  | Options: `Text`, `Date`, `Number`, `Currency`, `Link`. |
| Default Value | `default_value` | Data |  |  |
| Is Required | `is_required` | Check |  |  |
| Field Source | `field_source` | Select |  | Options: `Lead`, `Opportunity`, `Customer`, `Legal Case`, `Employee`, `Manual Entry`. |
