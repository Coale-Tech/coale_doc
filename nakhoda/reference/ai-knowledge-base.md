---
title: AI Knowledge Base
order: 130
---

An **AI Knowledge Base** is a named collection of reference documents (circulars, procedures, playbooks) that Nakhoda splits into chunks, converts to embeddings and stores in a local vector index, so a dashboard AI agent can quote them instead of answering from general knowledge. You link a knowledge base to a dashboard from [Dashboard AI Agent Config](dashboard-ai-agent-config.md). The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing data survives the move, and only its module changed to Nakhoda.

## How it works

1. You add documents to the **Documents** table (a child table of [AI Knowledge Document](ai-knowledge-document.md)) and save.
2. On save, any row whose status is `Queue` or `Failed` causes a background job to be queued on the `long` queue (timeout 1500 seconds, enqueued after the commit).
3. The job reads each pending row's file, extracts the text, splits it into chunks, asks the configured AI provider for embeddings and writes the chunks to a Chroma collection on disk. Each row ends as `Completed` (with its chunk count) or `Failed` (with the error).
4. When a user asks a question on a dashboard whose agent config points at this knowledge base, the five closest chunks the user is allowed to read are added to the prompt as reference material.

Embeddings use whichever AI provider is configured in [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md); no separate key is needed. A provider that has no embeddings API makes every row fail with that provider's error.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Unique. It is also the record name (`autoname` is `field:title`) and the basis of the vector collection name. The DocType does not allow renaming, so the title stays fixed after you save. |
| Status | `status` | Select | | Read-only. Options `Queue`, `In Progress`, `Completed`; default `Queue`. Set by the job: `Completed` when no row failed, otherwise back to `Queue`. |
| Chunk Size (Characters) | `chunk_size` | Int | | Default `1000`. Target size of each chunk sent to the embedding model. |
| Chunk Overlap (Characters) | `chunk_overlap` | Int | | Default `200`. Trailing characters carried from one chunk into the next. The splitter caps it at half the chunk size. |
| Description | `description` | Small Text | | What the knowledge base is for. Shown to administrators wiring it into a dashboard agent. |
| Documents | `documents` | Table (AI Knowledge Document) | | The source files. See [AI Knowledge Document](ai-knowledge-document.md). |
| Last Processed | `last_processed` | Datetime | | Read-only. Set at the end of every processing run. In a collapsed **Processing Status** section. |
| Last Error | `error` | Small Text | | Read-only. Set when the last run left one or more documents unprocessed. |

## Naming and type

- DocType: `AI Knowledge Base`, module Nakhoda, standard.
- Naming: by the `title` field.
- Track changes: yes.
- Child table: `documents` holds [AI Knowledge Document](ai-knowledge-document.md) rows.
- Linked from: the `knowledge_base` field of [Dashboard AI Agent Config](dashboard-ai-agent-config.md).
- Vector data: one Chroma collection per knowledge base, named `kb_` plus the title with unsupported characters replaced by `_`, held under the site's `private/chroma_kb` folder. It is not part of the database and is not included in a database backup.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| Nakhoda Intelligence | Yes | | | |
| Insights User | Yes | | | |
| System Manager | Yes | Yes | Yes | Yes |

Only System Manager can add documents or reindex. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

**On every save (`on_update`):**

- Rows removed from the table since the previous save have their chunks deleted from the vector index.
- A row whose `file` changed and whose status is not `Queue` is reset to `Queue` with `chunk_count` 0 and an empty error, and its old chunks are deleted. Without this the row would keep serving embeddings of the old file.
- If any row is `Queue` or `Failed` the processing job is queued.

**On delete (`on_trash`):** the whole vector collection is deleted. A failure to delete it (for example because it was never created) is ignored.

**The processing job (`process_knowledge_base`):**

- Skips rows that are not `Queue` or `Failed`.
- Sets a row to `In Progress`, extracts text, chunks it and stores the chunks, then sets `Completed` and the chunk count.
- Text extraction supports `.txt`, `.md`, `.markdown`, `.pdf` and `.docx`. A `.docx` is read for body paragraph text only; tables, headers and footers are not read.
- On an error the row becomes `Failed` with the first 500 characters of the message, and the full error is written to the Error Log under the title `AI Knowledge Base chunking failed: <knowledge base>/<row>`.
- At the end the knowledge base `status` is `Queue` if any row failed, otherwise `Completed`. `last_processed` is set, and `error` is set to "One or more documents failed to process; see row-level errors." or cleared.

**Error messages shown on a failed row:**

| Message | Cause |
|---|---|
| No extractable text found in the attached file. | The file produced no text, for example a scanned PDF with no text layer. |
| Could not resolve the attached file's path. | The attachment's file record or path is missing. |
| Unsupported file type '.{ext}'. Upload a .txt, .md, .pdf, or .docx file. | Any other extension. |

Provider errors (no embeddings support, bad key, timeout) are shown as the provider's own text.

**Reindex endpoint.** `nakhoda.api.intelligence.knowledge_base.reindex_knowledge_base` (POST, `kb_name`) requires write permission on the record, sets every row and the knowledge base to `Queue` and queues the same job. Use it after changing Chunk Size, Chunk Overlap or the embedding model, since a size change on its own does not requeue completed rows. It returns "Reindexing {n} document(s)." It does not delete old chunks first: each row's new chunks are upserted under the same ids, so if a document now produces fewer chunks than before, the surplus old chunks remain in the index.

> **Unverified:** whether a button for the reindex endpoint exists on the form. The DocType has no client script and a search of `frontend/src/` finds no caller, so call it from the console or the API.

## Who creates the records

Administrators create knowledge bases in the Desk list (**AI Knowledge Base**). The app creates none.

## Related pages

- [AI Knowledge Document](ai-knowledge-document.md)
- [Dashboard AI Agent Config](dashboard-ai-agent-config.md)
- [Reference overview](README.md)
