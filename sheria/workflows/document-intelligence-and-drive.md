---
title: Document intelligence and Drive
order: 100
---

Sheria keeps every matter's documents in Frappe Drive: one Drive folder per [Legal Case](../reference/legal-case.md), shared automatically with the people on the case. Files that land in Drive are then read by an OCR job, and their text becomes searchable. This page explains how case folders are created and shared, how to add documents, how the text index is built and searched, and how to check that your Drive version is compatible.

**Goal:** store case documents in the case's own Drive folder and find them later by what is written inside them.

**Who does it:** lawyers and legal assistants add documents (write permission on the case). Searching respects each user's read access to the case. A System Manager checks the setup.

## Before you start

- The Frappe Drive app is installed on the site. The firm Drive team is stored in **Drive Team** on the **Document Management** tab of [Sheria Settings](../reference/sheria-settings.md). It is created automatically; leave it blank to have one created (named after your default Company, or `Sheria Law Firm`).
- Python packages PyMuPDF, pytesseract and Pillow, and the `tesseract` program, are installed on the server (the Sheria installation covers the Python packages; Tesseract is an operating system package).
- Compatibility check (see "Verify the Drive version" below).

## Steps

### 1. Create the case; the folder is provisioned for you

1. Create a Legal Case as normal (see [Matter lifecycle](matter-lifecycle.md)).
2. After it is saved, a background job creates a **Legal Cases** root folder in the firm Drive team if needed, then a folder titled with the case ID inside it. The folder is stored in the case's **Drive Folder** field.

Access is granted when the folder is created and re-synced every time the case is saved:

| Who | Access |
|---|---|
| The assigned lawyer's user | Read, write, share, upload, comment |
| The case's owner and creator | Read, write, share, upload, comment |
| The client's portal user (found through the client's Contact) | Read and comment |

When the assigned lawyer or the client is changed, the old user's access to the folder is revoked and the new user's access is granted. Provisioning is best effort: if Drive is unavailable the case still saves, and the folder is created the next time you click **Open Drive Folder** (which creates it if missing) or upload a document.

### 2. Open the Files tab

1. Open the case and click the **Files** tab. It lists the Drive files in the case's folder. Who sees the list is decided by read permission on the case, not by the Drive folder's own sharing, so every staff member who can read the case sees its files.

![Files tab on a Legal Case with no Drive folder yet](../images/document-intelligence-and-drive-01-case-files-tab.png)

The screenshot shows a case that has no Drive folder yet (the sandbox has no provisioned folders); **Open in Drive** creates the folder if it is missing and opens it.

### 3. Add a document

1. On the case, click **Documents** > **Upload Document**, choose the file and set the **Document Name** and **Document Type**.
2. The file is moved into the case's Drive folder and a row is added to the case's documents table. The temporary attachment is removed.
3. Click **Documents** > **Open Drive Folder** to browse the folder in Drive (`/drive/d/<folder>`).

Errors you may see when uploading:

| Message | Meaning |
|---|---|
| `Uploaded file not found` | The upload was not stored; try again. |
| `This file is already attached to another document and cannot be moved` | The file already belongs to another record; upload a fresh copy. |
| `Not permitted to add documents to this case` | You lack write permission on the case. |

### 4. OCR runs automatically

1. When a file is added to Drive, a background job (queue `long`, 600 second limit) reads it:
   - PDFs: embedded text first; pages with fewer than 20 non-space characters are OCR'd with Tesseract at 200 dpi.
   - Images (`png`, `jpg`, `jpeg`, `tif`, `tiff`, `bmp`, `webp`): OCR with Tesseract.
   - Any other file type is marked `Not Applicable`. Files over 100 MB are marked `Failed`.
2. One [Document OCR Index](../reference/document-ocr-index.md) row per file records the status, engine, text and the case it belongs to. The row is `Completed` once text is stored.

![Document OCR Index list](../images/document-ocr-index-01-list.png)

OCR runs on your server only; no file contents are sent to an external service.

### 5. Search the text

1. In the web app, open **Search** and choose the **OCR Documents** tab, then type words that appear in the document. See [Frontend access](../getting-started/frontend-access.md).
2. Each hit shows a snippet of about 150 characters around the match and the case it belongs to. Hits on cases you cannot read are not shown. Up to 100 results are returned.
3. In Desk, Completed rows are also added to global search.

### 6. Re-run OCR for a file

If a row is `Failed`, fix the cause (for example a damaged PDF) and re-queue it through the `sheria.document_intelligence.api.reindex_drive_file` method with the Drive File's name. You need write permission on the index and read permission on the Drive File. It runs immediately and updates the same row. See [API reference](../administration/api-reference.md).

## Verify the Drive version

The OCR job and the case folder grant rely on the Frappe Drive data model, which changed between Drive releases. Run these once after installation or a Drive upgrade:

1. In **Desk**, open the DocType list and search for `Drive File`. The OCR trigger is registered on the `Drive File` DocType, so if your release has no such DocType, new uploads do not start OCR automatically.
2. Upload a small text-bearing PDF to a test case, wait a minute, and open **Document OCR Index**. A row for it should exist.

> **Requires external service configuration:** the Frappe Drive app at a release that provides the `Drive File` DocType, and Tesseract installed on the host.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| No Document OCR Index row | The Drive File event did not fire (see compatibility above), or the worker for the `long` queue is stopped. | Check the Drive version, then the worker. |
| Status `Not Applicable` | Unsupported type, or the file's path on disk could not be found (files in S3-style storage). | Use a supported type and local storage. |
| Status `Failed`: `Extraction returned no text` | A blank or unreadable scan. | Rescan at higher quality; re-index. |
| Status `Failed`: `File exceeds 100MB OCR size limit` | The file is too large. | Split it. |
| OCR Documents search shows nothing | Rows not `Completed`, or you cannot read the case. | Check the index rows and the case permissions. |
| Client cannot see the folder | The client's Contact has no linked portal user. | Link the Contact to a user; save the case to re-sync access. |

## Related pages

- [Document OCR Index](../reference/document-ocr-index.md)
- [Cloud sync](cloud-sync.md)
- [Matter lifecycle](matter-lifecycle.md)
- [Sheria Settings](../reference/sheria-settings.md)
- [Client portal and external counsel](client-portal-and-external-counsel.md)
- [Troubleshooting](../administration/troubleshooting.md)
