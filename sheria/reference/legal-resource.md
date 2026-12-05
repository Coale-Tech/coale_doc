---
title: Legal Resource
order: 220
---

A **Legal Resource** is a published article, FAQ, guide, news item, form or template for clients and website visitors. Only records with **Published** ticked are returned by the public `get_legal_resources` endpoint.

![Legal Resource form](../images/client-intake-and-services-08-legal-resource.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes |  |
| Category | `category` | Select |  | Options: `Articles`, `FAQs`, `Guides`, `Legal Updates`, `News`, `Forms`, `Templates`. |
| Published | `published` | Check |  |  |
| Publication Date | `publication_date` | Date |  |  |
| Author | `author` | Data |  |  |
| Content | `content` | Text Editor |  |  |
| File Attachment | `file_attachment` | Attach |  |  |
| External Link | `external_link` | Data |  |  |
| Tags | `tags` | Small Text |  |  |

## Naming and type

- DocType: `Legal Resource` (module Client Services), standard.
- Naming: `hash`.
- Linked DocTypes: none.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
| Client | Yes |  |  |  |  |
