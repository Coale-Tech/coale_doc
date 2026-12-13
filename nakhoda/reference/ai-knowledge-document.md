---
title: AI Knowledge Document
order: 140
---

An **AI Knowledge Document** is one source file inside an [AI Knowledge Base](ai-knowledge-base.md). It is a child table: you never open it on its own, you add rows to the **Documents** grid of a knowledge base. Each row tracks the processing state of its own file. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing data survives the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Display name of the document. It is stored with every chunk and the AI agent quotes it as the source, so use a name a reader will recognise. |
| File | `file` | Attach | Yes | PDF, DOCX, Markdown or plain text. Re-attaching a new file re-chunks and re-embeds it on the next run. |
| Status | `status` | Select | | Read-only. Options `Queue`, `In Progress`, `Completed`, `Failed`; default `Queue`. |
| Chunk Count | `chunk_count` | Int | | Read-only. Number of chunks stored for this file; `0` until processed. |
| Error | `error` | Small Text | | Read-only. The first 500 characters of the failure message. |

All fields except `title` and `file` are set by the processing job, not by you.

## Naming and type

- DocType: `AI Knowledge Document`, module Nakhoda, child table (`istable`). The parent field is `documents` on `AI Knowledge Base`.
- Naming: the standard child-row hash name. That name is the `source_id` stored with every chunk in the vector index, which is how a row's chunks are found and deleted.
- Linked DocTypes: parent [AI Knowledge Base](ai-knowledge-base.md).

## Permissions

A child table has no permission rows of its own. Access follows the parent: see the table on [AI Knowledge Base](ai-knowledge-base.md). When the agent retrieves chunks it keeps only those whose source row the asking user can read through the parent, so a user without read access to the knowledge base never receives its text.

## Controller behaviour

The controller class `AIKnowledgeDocument` has no methods. All behaviour lives on the parent:

- A saved row with status `Queue` or `Failed` is picked up by the processing job.
- Changing `file` on a row that is `Completed`, `In Progress` or `Failed` resets it to `Queue`, clears `chunk_count` and `error` and deletes its old chunks.
- Deleting a row deletes its chunks.
- Failure messages are listed on [AI Knowledge Base](ai-knowledge-base.md).

## Who creates the records

Administrators add rows by attaching files in the **Documents** grid of a knowledge base. The processing job updates `status`, `chunk_count` and `error` directly in the database without changing the modified timestamp.

## Related pages

- [AI Knowledge Base](ai-knowledge-base.md)
- [Dashboard AI Agent Config](dashboard-ai-agent-config.md)
- [Reference overview](README.md)
