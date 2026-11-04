---
title: English and French translation
order: 130
---

Free-text fields that staff type in English or French are translated automatically into the other language by a background job that calls DeepL. The original is never overwritten; the translation goes to a companion field.

## Goal

Know which fields are translated, how failures are retried, and what to configure.

## Prerequisites

- A DeepL API key in the site configuration under `deepl_api_key` (read by `coale_guardaops.utils.deepl`; the request goes to `https://api-free.deepl.com/v2/translate`).
- A running scheduler and the `long` worker queue.

## Fields

| DocType | Source field | Companion fields |
|---|---|---|
| Occurrence | Description, Resolution Notes | `description_en`, `description_fr`, `resolution_notes_en`, `resolution_notes_fr` |
| Client Site | Special Requirements | `special_requirements_en`, `special_requirements_fr` |

## What the system does

1. On every update (`doc_events` for Occurrence and Client Site) `enqueue_translation` compares each translatable field with the saved value. Only changed, non-empty fields are queued, on the `long` queue.
2. `translate_fields_async` detects the language of each value, picks the opposite one (English to French, anything else to English) and calls DeepL, then writes the result to the companion field of the target language and the original to the companion of the source language.
3. When DeepL returns nothing (`DeepL returned None - API key missing or request failed`) or raises, a **Translation Failure Log** row is created for the DocType, record and field with `retry_count` 0 and `last_error` (140 characters). Later failures for the same combination increase the count.
4. Hourly, `retry_failed_translations` re-runs entries whose `retry_count` is below 3; at most four attempts happen in all. Entries are kept as an audit trail.
5. `patches/v1_1/backfill_translation_fields` copies existing English text to the `_en` companion fields on upgrade.

Reference: [Translation Failure Log](../reference/translation-failure-log.md), [Translation administration](../administration/translation.md).

> The Translation Failure Log and the companion fields were not present in the sandbox database used for the screenshots (it was behind the source); this page is from the source.

## Verify

1. Save an Occurrence with a French description; after the worker runs, `description_en` and `description_fr` are filled.
2. System Manager sees no new Translation Failure Log rows when the key is valid.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Companion fields stay empty | No `deepl_api_key`, no worker, or queue stopped | Set the key, start workers |
| Failure logs accumulate | DeepL quota or network error | Fix the cause; the hourly job retries up to three times |
