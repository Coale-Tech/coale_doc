---
title: Curating the semantic model
order: 20
---

The semantic model is Nakhoda's description of your data: for each document, what one row is, what each column means, and which words people use for it. Ask retrieves from it to choose which tables to query. Curating it is the most effective way to improve answers, because a model that picks the wrong table cannot be rescued by a good prompt.

## Before you start

- You need the `Nakhoda Admin` or `System Manager` role to save changes. `Nakhoda User` can only read.
- The model is generated automatically. You edit what the generator got wrong; you do not build it from nothing.

## What is generated and what you own

`Nakhoda Semantic Model` rows are created by `semantic/curation.py` for the documents that your site actually uses. A scan runs after every `bench migrate` (as a background job), and `semantic.profile.refresh` runs daily on the `daily_long` scheduler. The sync upserts rows for existing documents and never overwrites prose you edited.

Nakhoda's own DocTypes are excluded from seeding.

A row counts as **curated** when its purpose text or any synonym was edited by hand. The flag is derived in the controller. Clearing the fields hands the row back to the generator.

## Edit a document

1. Open `/nakhoda` and click **Settings** at the bottom of the sidebar.
2. Select the **Semantic Model** tab. The cards at the top show **Documents used**, **Modelled** (modelled / used), **Written by hand** and **With synonyms**.
3. Find the document using the search box ("Search documents"). Tick **Written by hand only** to list only curated rows.
4. Click a row. The editor dialog shows the stats (Rows, Charts, Never filled, Schema cost in tokens) and these fields:

   | Field | What to write |
   |---|---|
   | Description | One or two sentences saying what one row is and when to use it. Shown to the model in place of the generated text |
   | Synonyms | The words your team uses for it, comma-separated, for example "invoice, bill, sale" |
   | Columns table (Column, Type, Domain, Synonyms) | Filter the list, then fix column synonyms. Column descriptions are also editable |

5. Click **Save**.

If a column you changed no longer exists, saving fails with "{doctype} has no column {fieldname}" (title "Unknown Column").

Only synonyms are scored during retrieval. Descriptions change what the model reads, not which tables are selected.

## Regenerate

The **Regenerate** dropdown offers **Refresh described documents** and **Seed every used document**. Each queues a background job named `nakhoda-semantic-sync` on the `long` queue. The notices are "Queued: re-deriving every described document.", "Queued: re-deriving N documents." and "Already running." when a job is in flight.

Use it after a customisation that adds or removes fields.

## Certified metrics

A `Nakhoda Metric` fixes the definition of a number, so every answer uses the same formula. Open `/app/nakhoda-metric` and create a record:

| Field | Meaning |
|---|---|
| `metric_name` | Autoname and the term people use, for example "Net sales" |
| `document` and `fieldname` | The document and column to aggregate |
| `aggregate` | Sum, Count, Distinct Count, Average, Min or Max |
| `definition` | The business definition, in words |
| `filters` | Fixed filters, for example submitted only |
| `grain` | What the figure is per (day, customer, month) |
| `synonyms` | Other names for the metric. These feed retrieval |
| `steward` | The person who answers questions about it |
| `certified` | Tick once reviewed |

`Nakhoda Metric` permissions: `System Manager` and `Nakhoda Admin` read, write, create and delete; `Nakhoda User` reads only. Metric names and synonyms are scored in retrieval; `definition` and `filters` are not.

## Spaces

A `Nakhoda Space` (`/app/nakhoda-space`, autoname from `title`) holds a `default_source`, an `is_default` flag, a `disabled` flag and `instructions`. Instructions are capped at 20 non-blank lines: "Instructions must be {0} lines or fewer (got {1})." Only one space can be the default.

> **Unverified:** Spaces are applied by the legacy `manager.ask` and `thread` paths. The live Flow-based Ask path does not read them.

## Verify

- After saving, ask a question that uses one of your synonyms and open **Inspect N steps**. The first `source` operation should name your document.
- Reopen the document in the editor. It should carry the **Written** badge.
- A **No parent** badge marks an orphan child table whose parent document is not modelled.

## Errors

| Message | Fix |
|---|---|
| Not permitted | Saving needs `Nakhoda Admin` or `System Manager` (`frappe.only_for`) |
| {doctype} has no column {fieldname} | A column in your edit was removed or renamed; reload the editor |
| Already running. | A sync job is queued or running. Wait for it |
