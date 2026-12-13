---
title: AI model and quotas
order: 110
---

Ask and the dashboard chat agents run on Frappe Flow, so they use a `Flow Model` that you add to Flow, not a provider key stored in Nakhoda. This page covers choosing that model, capping how many questions are answered, and switching individual agents on and off. The caps exist because every generated answer costs money or provider quota, and one runaway user should not exhaust it for the team.

## Before you start

- You need read on `Nakhoda Settings` to see the tab and write to change it.
- At least one `Flow Model` must exist. Add one at `/app/flow-model` with a provider key or a ChatGPT subscription login.

## Choose the model

1. Open `/nakhoda`, click **Settings** in the sidebar, and select **AI Model**.
2. With no enabled model the tab says "No model is enabled. Add one under Flow Model (a provider key, or a ChatGPT subscription login), then reload this page." The link goes to `/app/flow-model`.
3. Pick the model for **Use for all agents**. The tab calls `nakhoda.api.agents.set_model`, which sets the model on every Flow Agent whose `app` is `nakhoda`.

New agents take the first enabled `Flow Model` until you choose one.

## Set the quota

On the **AI Model** tab:

| Control | Field on `Nakhoda Settings` | Meaning |
|---|---|---|
| **Quota Reset** | `quota_reset_schedule` | Window: Disabled, Daily, Weekly or Monthly |
| **Request Quota** | `daily_ai_quota` | Requests per window. `0` means no cap. Blank uses the default of 100 |
| Usage strip: "Quota this window", "Last answer" | read-only `ai_quota_used`, `last_ai_answer`, `quota_window_start` | Current consumption |

How counting works (`agent/quota.py`):

- A request is counted when a question is answered through Flow (`quota.consume()`), not when a provider is called. A verified query consumes nothing.
- The window is evaluated on read, using `quota_window_start`. A new window starts the counter again.
- The daily scheduler events `agent.quota.reset_quota` and `ml_engine.reset_ai_quota` run only as a backstop.
- When the count reaches the cap, Ask returns "The AI question limit for this period is used up."

## Agents tab

The **Agents** tab lists one row per dashboard agent. See [Dashboard agents and chat](dashboard-agents-and-chat.md) for the toggle, model, skills and **Guidance** controls. A **Not set up** badge appears when Flow has no matching agent yet.

## Two separate AI settings

| Surface | What it reads |
|---|---|
| **Ask** and dashboard chat | `Flow Model` and `Nakhoda Settings` (this page) |
| **AI Insights** page and the forecasting models | The provider in `/app/nakhoda-intelligence-settings` (see [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md)) |

The **AI Model** tab says so in a note: the AI Insights page and the forecasting models still use their own provider, set in `/app/nakhoda-intelligence-settings`.

## Verify

- After choosing a model, ask a question and open the receipt. It names the model.
- Ask until you exceed a small quota (for example 2). The next question returns the "limit ... used up" message, and the usage strip shows 2.

## Errors

| Message | Fix |
|---|---|
| {0} is not an enabled Flow Model. | Enable it in Flow first |
| AI is not set up. Add a model under Flow settings, then run migrate. | No enabled model; add one and migrate |
| The AI question limit for this period is used up. | Raise the quota or wait for the window to roll |

> **Unverified:** `agent/providers.py` and `agent/tiers.py` (FAST, BALANCED, PREMIUM, with environment overrides `NAKHODA_AGENT_MODEL_<TIER>`) belong to the legacy `manager.ask` path. Comments in the app refer to per-provider keys and an `enable_ai` switch on `Nakhoda Settings` that the current **AI Model** tab does not show.
