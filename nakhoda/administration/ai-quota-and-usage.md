---
title: AI quota and usage
order: 50
---

Nakhoda limits AI use with quotas so that a free model tier or a paid key is not exhausted by one busy afternoon. There are two independent quota counters because the app contains two settings documents, and they behave differently. Read this page before you tell users "the limit is N a day".

## Two counters

| | Ask and agent stack | Intelligence (dashboard AI) stack |
|---|---|---|
| Settings document | **Nakhoda Settings** | **Nakhoda Intelligence Settings** |
| Limit field | `daily_ai_quota` (default 100) | `daily_ai_quota` (default 100) |
| Counter field | `ai_quota_used` | `ai_quota_used` |
| Value `0` | **Unlimited** | **Means 100** (`cint(daily_ai_quota) or 100`) |
| Reset | Lazy window, see below | Zeroed daily by the `reset_ai_quota` scheduler job |
| What is counted | One per **answered generated question**, not per provider call | One per AI provider call (`increment_quota`, committed immediately) |
| Master switch | `enable_ai` (default on) | `enable_ai_analytics` (default off) |

A third reader, the intelligence model router, uses `daily_ai_quota or 1000` as the base for its 70/25/5 split across models (see [AI providers and models](ai-providers-and-models.md)). With the field at its default of 100, the split is based on 100; it only falls back to 1000 when the field is empty or 0. The status endpoint `api/ai_settings.get_ai_status` reports `daily_quota = cint(...) or 100`.

> The duplicated settings and the three different meanings of `0` are inconsistencies in the app, carried over from merging the previous Coale Insights fork. Set an explicit non-zero value in **Nakhoda Intelligence Settings** and do not rely on `0`.

## Ask and agent quota (Nakhoda Settings)

| Field | Meaning |
|---|---|
| `daily_ai_quota` | Questions allowed per window. `0` means no cap. |
| `quota_reset_schedule` | `Disabled`, `Daily`, `Weekly` or `Monthly`. The window is 1 day, 7 days or 1 calendar month. `Disabled` never resets. |
| `quota_window_start` | When the current window began. A missing value counts as "due". |
| `ai_quota_used` | Questions consumed in the window. |
| `last_ai_answer` | When the last generated answer was produced. |

The window is evaluated **lazily**: `reset_if_due` runs whenever the quota is read or consumed, and again from the `daily` scheduler job as a backstop. A site with the scheduler stopped still resets on the next question after the window ends.

What consumes quota:

- **Ask** (the Flow path, `ai/ask.py`) calls `quota.consume()` once it has started the Flow run, so a run that later fails still counts. The older manager path calls it after an answered generated question.
- A **verified query** match does not consume quota and works when AI is off.
- A question that fails before an answer (for example no model configured) does not consume quota.

When the quota is spent, Ask returns `The AI question limit for this period is used up.` and the older manager returns `The AI request quota for this period is used up (Nakhoda Settings, AI Provider tab).`

`quota.status()` returns `quota_used`, `daily_quota`, `unlimited`, `reset_schedule`, `window_start` and `last_answer`; the settings screen shows these.

## Intelligence quota (Nakhoda Intelligence Settings)

`BaseAIProvider.check_quota` compares `ai_quota_used` with `daily_ai_quota` before a call, and `increment_quota` adds one after it. The `daily` scheduler job `reset_ai_quota` sets the counter to `0` at the daily boundary. The counter is shared by every user of the site.

## Where usage is recorded

| Record | Written by | Contains | Who can read it |
|---|---|---|---|
| **Nakhoda Agent Run** | Every question on the older manager path, always (`ignore_permissions`) | `user`, `space`, `question`, `source` (`generated` or `verified`), `matched_verified_query`, `thread_turn`, `tier`, `tier_reason`, `model`, `escalated`, `escalation_reason`, `degraded`, `degradation_reason`, `operations`, `assumptions`, `sql`, `row_count`, `execution_time`, `status` (`ok` or `error`), `error` | `System Manager` and `Nakhoda Admin` (read, write, create, delete); `Nakhoda User` (read, create). See [Nakhoda Agent Run](../reference/nakhoda-agent-run.md). |
| **AI Usage Log** | `AIModelRouter._update_usage` on the intelligence router | `model`, `user`, `timestamp`, plus the fields below | `System Manager` (full), `Nakhoda Intelligence` (read), `Insights User` (read). Named `AILOG-.YYYY.-.#####`. See [AI Usage Log](../reference/ai-usage-log.md). |
| **Flow Run** | Frappe Flow | The Ask and domain-agent runs | Flow's own permissions |

**AI Usage Log** also has `query_hash`, `complexity` (`simple`, `medium`, `complex`), `tokens_used` and `processing_time`. Today `_update_usage` fills `model`, `user`, `timestamp` and a `response_time` key. The DocType has no `response_time` field (its timing field is `processing_time`), and nothing writes `query_hash`, `complexity` or `tokens_used`. In practice a log row records that a call happened, with which model and who, and not its cost or duration. The router counts today's rows per model (`timestamp` since local midnight) to enforce its per-model share.

> **Unverified:** whether Frappe drops the unknown `response_time` key silently on insert in your Frappe version. It does not raise in the code paths read; confirm on a dev site if you need duration figures.

## Reading usage

- **Questions today and who asked them:** list **Nakhoda Agent Run** filtered on `creation` and `status`.
- **Escalation rate:** filter **Nakhoda Agent Run** on `escalated = 1`. A rising share means the `FAST` model is failing on questions it used to answer.
- **Per-model calls today (intelligence stack):** group **AI Usage Log** by `model`.
- **Flow-based answers:** **Flow Run** lists the runs; **Nakhoda Agent Run** does not contain them.
