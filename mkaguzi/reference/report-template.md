---
title: Report Template
order: 260
---

A Report Template stores layout and styling settings for a type of audit report: which sections to include, fonts, page setup, header colours, table style, severity highlight colours and footer text. Audit managers define one default template per report type. The settings are available to code through `get_template_config`.

**Module:** Reporting. **Kind:** standard.

![Report Template list view with a sample record](../images/report-template-01-list.png)

![Report Template form, Details tab with sample data](../images/report-template-02-form.png)

## Naming

Naming rule `default`.

Title field: `template_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Template ID** | `template_id` | Data | v |  |  | Generated as RT-<year>-<NNNN> when empty. Unique. List view. |
| **Template Name** | `template_name` | Data | v |  |  | List view. |
| **Template Type** | `template_type` | Select | v |  | `Full Audit Report`, `Executive Summary`, `Management Report`, `Board Report`, `Compliance Report` | List view. |
| **Description** | `description` | Small Text |  |  |  |  |
| **Is Default Template** | `is_default` | Check |  |  |  | Only one default per template type; ticking it clears the flag on the others. |
| **Is Active** | `is_active` | Check |  | `1` |  |  |

### Header & Body - Header Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Header Section** | `header_section` | Check |  | `1` |  |  |
| **Company Logo** | `logo_attachment` | Attach |  |  |  |  |
| **Company Name** | `company_name` | Data |  |  |  |  |
| **Report Title Format** | `report_title_format` | Select |  | `Centered Bold` | `Centered Bold`, `Left Aligned`, `Right Aligned`, `Custom` |  |
| **Header Background Color** | `header_background_color` | Color |  | `#FFFFFF` |  | Stored value, returned in the header group of `get_template_config`. |
| **Header Text Color** | `header_text_color` | Color |  | `#000000` |  |  |
| **Header Font Size** | `header_font_size` | Select |  | `14pt` | `10pt`, `12pt`, `14pt`, `16pt`, `18pt`, `20pt` |  |

### Header & Body - Body Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Body Section** | `body_section` | Check |  | `1` |  |  |
| **Font Family** | `font_family` | Select |  | `Arial` | `Arial`, `Times New Roman`, `Calibri`, `Helvetica`, `Georgia`, `Verdana` |  |
| **Font Size** | `font_size` | Select |  | `11pt` | `8pt`, `9pt`, `10pt`, `11pt`, `12pt`, `14pt` |  |
| **Line Height** | `line_height` | Select |  | `1.2` | `1.0`, `1.2`, `1.5`, `2.0` |  |
| **Page Margins** | `page_margins` | Select |  | `Normal (1 inch)` | `Narrow (0.5 inch)`, `Normal (1 inch)`, `Wide (1.5 inch)`, `Custom` |  |
| **Page Orientation** | `page_orientation` | Select |  | `Portrait` | `Portrait`, `Landscape` |  |
| **Paper Size** | `paper_size` | Select |  | `A4` | `A4`, `Letter`, `Legal`, `A3` |  |

### Content - Content Structure

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Content Structure** | `content_structure` | Check |  | `1` |  |  |
| **Include Executive Summary** | `include_executive_summary` | Check |  | `1` |  | One of the include_* flags returned in the content group of `get_template_config`. |
| **Include Background** | `include_background` | Check |  | `1` |  |  |
| **Include Audit Scope** | `include_audit_scope` | Check |  | `1` |  |  |
| **Include Audit Objectives** | `include_audit_objectives` | Check |  | `1` |  |  |
| **Include Findings Summary** | `include_findings_summary` | Check |  | `1` |  |  |
| **Include Detailed Findings** | `include_detailed_findings` | Check |  | `1` |  |  |
| **Include Recommendations** | `include_recommendations` | Check |  | `1` |  |  |
| **Include Appendices** | `include_appendices` | Check |  | `1` |  |  |

### Styling & Footer - Styling Options

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Styling Options** | `styling_options` | Check |  | `1` |  |  |
| **Table Border Style** | `table_border_style` | Select |  | `Standard` | `None`, `Standard`, `Thick`, `Dotted`, `Dashed` |  |
| **Table Header Background** | `table_header_background` | Color |  | `#E6E6E6` |  |  |
| **Alternate Table Row Colors** | `table_alternate_rows` | Check |  | `1` |  |  |
| **Critical Findings Highlight** | `highlight_critical_findings` | Color |  | `#FF0000` |  | Colour value returned in the styling group for use by your own print format. |
| **High Findings Highlight** | `highlight_high_findings` | Color |  | `#FFA500` |  |  |
| **Medium Findings Highlight** | `highlight_medium_findings` | Color |  | `#FFFF00` |  |  |

### Styling & Footer - Footer Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Footer Section** | `footer_section` | Check |  | `1` |  |  |
| **Footer Text** | `footer_text` | Small Text |  | `Confidential - Internal Audit Report` |  | Defaults to `Confidential - Internal Audit Report`; returned in the footer group. |
| **Include Page Numbering** | `page_numbering` | Check |  | `1` |  |  |
| **Footer Font Size** | `footer_font_size` | Select |  | `9pt` | `8pt`, `9pt`, `10pt`, `11pt`, `12pt` |  |
| **Footer Alignment** | `footer_alignment` | Select |  | `Center` | `Left`, `Center`, `Right` |  |

### Audit Info - Audit Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Created By** | `created_by` | Data |  |  |  | Read-only. |
| **Creation Date** | `creation_date` | Date |  |  |  | Read-only. |
| **Modified By** | `modified_by` | Data |  |  |  | Read-only. |
| **Last Modified** | `last_modified` | Datetime |  |  |  | Read-only. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Internal Auditor | v | v | v | v | v | v | v |
| Audit Manager | v |  |  |  | v | v | v |

## Behaviour

- The `template_id` is generated as `RT-<year>-<NNNN>`; the document gets a system-generated name and `title_field` is `template_name`.
- Validation: `A default template already exists for {0}. Please uncheck 'Is Default Template' for the existing template first.` (error) when you tick Is Default Template and another template of the same type is already default.
- On update, when `is_default` becomes checked, `is_default` is cleared on every other template of the same `template_type`.
- On save, `created_by` and `creation_date` are set once and `modified_by` and `last_modified` are set on every save.
- `get_default_template(template_type)` (whitelisted) returns `{name, template_name}` of the active default template for the type, otherwise the first active template of that type, otherwise nothing.
- `get_template_config(template_name)` (whitelisted) returns the settings as nested groups: header, body, content (the include_* flags), styling and footer.
- `create_default_templates()` (whitelisted) creates a `Default <type>` template for each of the five template types that has no default. Executive Summary turns off detailed findings and appendices and uses Landscape; Board Report uses header colour #2E4057, white header text and critical highlight #DC143C; Compliance Report is named `Default Compliance Report` and turns off the executive summary and background sections. A message `Created default template: {0}` is shown for each.
- Installation seeds six templates, none marked default: Executive Summary (1-Page Board) (Executive Summary), Detailed Audit Report (IIA 2400 Standard) (Full Audit Report), Management Letter and Follow-up Report (Management Report), Quality Assurance Review Report (Compliance Report) and Annual Audit Activity Report (Board Report).
- The template has no text placeholders. It stores settings only; the Audit Report controller does not read the template (`report_template` on Audit Report is a stored link) and no print format in the app reads these settings.

## Related pages

- [Reference index](README.md)
