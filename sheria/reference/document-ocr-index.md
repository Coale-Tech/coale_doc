---
title: Document OCR Index
order: 310
---

A **Document OCR Index** row stores the text that Sheria extracted from one file in the firm's Drive (a scanned pleading, a photographed letter, a PDF), together with its status and a link to the matter it belongs to. The text feeds Desk global search and the OCR Documents search in the web app. Rows are created and updated by the background OCR job; you normally only read them. How files get here is described in [Document intelligence and Drive](../workflows/document-intelligence-and-drive.md).

**Module:** Document Intelligence. **Kind:** standard DocType, no workflow, no child tables.

![Document OCR Index list view](../images/document-ocr-index-01-list.png)

![Document OCR Index form, completed extraction](../images/document-ocr-index-02-form-completed.png)

![Document OCR Index form, failed extraction](../images/document-ocr-index-03-form-failed.png)

The rows shown are sandbox data written for this documentation. No OCR job was run to produce them.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Drive File Name | `source_file` | Data | No | The record name of the Drive File that was scanned. It is the key the job uses to find an existing row, so one Drive File has one row. This is also the title of the record. |
| Reference DocType | `reference_doctype` | Link to `DocType` | No | `Legal Case` when the file sits inside a case folder; otherwise `Drive File`. |
| Reference Name | `reference_name` | Dynamic Link | No | The [Legal Case](legal-case.md) (or Drive File) the text belongs to. Search results use it to check that the person searching may read that record. |
| Source Path | `source_path` | Data | No | Read-only. Path of the file on the server's disk at the time of the scan. |
| OCR Status | `ocr_status` | Select | No | `Pending`, `Processing`, `Completed`, `Failed` or `Not Applicable`. Default `Pending`. See below. |
| OCR Engine | `ocr_engine` | Data | No | `tesseract+pymupdf` for PDFs, `tesseract` for images. Empty when nothing was extracted. |
| Processed On | `processed_on` | Datetime | No | When the job last finished with this file. |
| Error Message | `error_message` | Small Text | No | Why extraction failed, for example `Extraction returned no text` or the file size message. |
| Extracted Text | `extracted_text` | Long Text | No | The full text. This is what search matches against. |
| Snippet | `snippet` | Small Text | No | Read-only. The first 160 characters of the text with whitespace collapsed, followed by an ellipsis when truncated. Used as a quick preview. |

### OCR Status

| Status | Meaning |
|---|---|
| `Pending` | Default for a row created by hand. The job does not use it. |
| `Processing` | The job started on this file. |
| `Completed` | Text was extracted and stored. The row is added to global search. |
| `Failed` | The job started but no text came out (`Extraction returned no text`), the file is larger than 100 MB, or an error was raised. See **Error Message**. |
| `Not Applicable` | The file type is not supported (anything other than PDF and common image formats), or its path on disk could not be resolved (for example the file is held in cloud object storage instead of on the server's disk). |

How text is extracted: for a PDF the embedded text is read first and Tesseract OCR (at 200 dpi) is used only for pages with fewer than 20 non-space characters; images (`png`, `jpg`, `jpeg`, `tif`, `tiff`, `bmp`, `webp`) go straight to Tesseract. No file leaves the server: OCR runs locally on the web server with PyMuPDF and Tesseract.

## Naming and type

- Naming: random hash (for example `ufrmto1fn1`). Title field: **Drive File Name**.
- Linked DocTypes: DocType (via **Reference DocType**), and the document named by **Reference Name**.
- Track changes: on. Cannot be created through Data Import.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |

The web app's OCR search does not rely on this table-level permission alone: for every hit it also checks that the user can read the referenced case. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- `before_save` fills **Snippet** from **Extracted Text** only when the snippet is empty.
- Rows are written by `sheria.document_intelligence.ocr_engine.process_drive_file`, a background job on the `long` queue (600 second timeout) that runs as Administrator. It upserts one row per Drive File: set `Processing`, extract, then set `Completed` with the text and engine, or `Failed` with the message. Completed rows are also pushed into Desk global search.
- The job is queued by the `after_insert` event on `Drive File`. Re-running it for a file is possible through the whitelisted method `sheria.document_intelligence.api.reindex_drive_file(drive_file_name)`: it needs write permission on the index and read permission on the Drive File, runs immediately and throws `Drive File not found` for an unknown name.
- `sheria.document_intelligence.api.search_documents(query, doctype_filter, limit)` searches only `Completed` rows with a `LIKE` match, returns about 150 characters of context per hit and caps `limit` at 100.

> **Requires external service configuration:** the Frappe Drive app and Tesseract installed on the host. See [Document intelligence and Drive](../workflows/document-intelligence-and-drive.md).

## Related pages

- [Document intelligence and Drive](../workflows/document-intelligence-and-drive.md)
- [Cloud sync](../workflows/cloud-sync.md)
- [Sheria Settings](sheria-settings.md) (Document Management tab)
- [Legal Case](legal-case.md)
- [API reference](../administration/api-reference.md)
