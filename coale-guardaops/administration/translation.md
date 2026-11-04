---
title: Translation and languages
order: 60
---

Coale GuardaOps supports English and French. Two separate mechanisms exist: the **interface translation** (static strings) and the **automatic content translation** of free text with DeepL. This page covers configuration, behaviour and failure handling.

## Interface translation

The app ships `coale_guardaops/translations/fr.csv` with 290 lines of the form `source string,French string,`. They are standard Frappe translations: a user whose Desk language is French sees them in Desk, in messages thrown by the app (`frappe._()`), and in the web app's server messages. Add or correct a line in that file and clear the cache (`bench --site <site> clear-cache`) to apply it. No other language is shipped.

The web app formats dates and times with `useLocale`: if the page language (`<html lang>`) or the browser language starts with `fr` it uses `fr-FR`, otherwise `en-GB`. The Android app has `values` and `values-fr` resource folders.

Alert texts built on the server for a recipient (`send_localized_message`) are rendered in that user's language: the helper switches `frappe.local.lang` to the user's language, translates the template, then restores the previous language. On any failure it logs `send_localized_message failed for user <user>: <error>` (Error Log, body `Localization`) and returns the English template.

## Automatic content translation

Two fields hold free text typed by staff and are translated automatically so that English- and French-speaking readers each see their language:

| DocType | Source field | Companion fields |
|---|---|---|
| [Occurrence](../reference/occurrence.md) | `description` | `description_en`, `description_fr` |
| [Occurrence](../reference/occurrence.md) | `resolution_notes` | `resolution_notes_en`, `resolution_notes_fr` |
| [Client Site](../reference/client-site.md) | `special_requirements` | `special_requirements_en`, `special_requirements_fr` |

> **Unverified:** the companion fields exist in the source but were not visible on the sandbox site, whose database is behind the source (see [Troubleshooting](troubleshooting.md#known-issues)). Run `bench --site <site> migrate` to add them.

### How it works

1. The `on_update` hook (`hooks.py` `doc_events`) calls `enqueue_translation` for Occurrence and Client Site on every save.
2. For each translatable field with text, it compares the value in the form with the value stored in the database. Only changed fields are processed; a save that changes nothing enqueues nothing.
3. A background job `translate_fields_async` is placed on the **`long`** queue (executed immediately when `frappe.flags.in_test` is set).
4. For each field the job detects the language of the text with the `langdetect` library (seeded for stable results). Text shorter than 20 characters is assumed English; any language other than French is treated as English.
5. It calls DeepL: source = detected language, target = the other one (`fr` ↔ `en`), using the **free** DeepL endpoint `https://api-free.deepl.com/v2/translate` with a 10 second timeout.
6. It writes the original text into `<field>_<source>` and the translation into `<field>_<target>` using `frappe.db.set_value` with `update_modified=False`, so the document's modified time and version history are unchanged and `on_update` does not fire again.

The base field (`description`, ...) is never altered.

### Configuration

Add the key to the site's `site_config.json`:

```json
{ "deepl_api_key": "<your DeepL API key>" }
```

The key must be valid for the free DeepL API host above; a Pro key is rejected by that host. [Inference: the code hard-codes the free host; there is no setting for the Pro host.] Without the key, every translation attempt logs `DeepL API key not configured` in the Error Log and creates a Translation Failure Log row. Restart the workers after changing `site_config.json`.

The `langdetect` Python package is a dependency declared in `pyproject.toml` (`langdetect>=1.0.9`); `bench setup requirements` or the app install installs it.

### Failures and retries

When DeepL returns nothing, or any exception occurs, a [Translation Failure Log](../reference/translation-failure-log.md) is written for the combination of DocType, record and field:

- First failure: a new log with `retry_count` 0 and `last_error` set to the message cut to 140 characters (`DeepL returned None — API key missing or request failed` when the call returned nothing).
- Later failures for the same field: `retry_count` + 1, `last_error` updated.

The hourly scheduled job `retry_failed_translations` selects logs with `retry_count` below **3** and runs the translation again, so a field is tried at most about four times in total (the initial attempt and three retries) before it is left alone. Successful retries do **not** delete or reset the log row: a log with a low count can therefore refer to a field that has since been translated. Check the companion field itself, not the log, to know whether a translation exists.

The Translation Failure Log is readable by System Manager only (see the [reference page](../reference/translation-failure-log.md)).

### Backfill patch

`coale_guardaops.patches.v1_1.backfill_translation_fields` (listed in `patches.txt`) runs once when the site is migrated. For every Occurrence and Client Site with text in a translatable field it copies that text into `<field>_en` (whatever language it is written in) and enqueues a translation job on the `long` queue (timeout 120 s). The job then detects the real language and overwrites both companions correctly. If DeepL is not configured the `_en` companion keeps the original text and failures are logged as above.

## Reading translated text in code

`get_localized_field(doc, field, user_lang)` returns `doc.<field>_<lang>` if non-empty, otherwise the base field. Use it when building messages or reports in the reader's language.

## Related

- [Scheduled jobs](scheduled-jobs.md), [Logs and error messages](logs-and-errors.md)
- [Hooks explained](../developer/hooks.md)
