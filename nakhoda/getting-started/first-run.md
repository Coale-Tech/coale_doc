---
title: First run
order: 30
---

After [installation](installation.md), a site can open `/nakhoda` but cannot answer a question yet: Ask needs a Frappe Flow model, a migrate so the agent exists, and the Flow User role for each person who asks. This page walks through those steps in order, then the optional ones, then your first question.

## Checklist

| # | Step | Where | Why it matters |
|---|---|---|---|
| 1 | Add a **Flow Model** and enable it | Desk, `/app/flow-model` | Ask runs on Frappe Flow. With no enabled Flow Model, the agent is never created. |
| 2 | Run `bench --site <site> migrate` | Terminal | Frappe writes the `Nakhoda Analyst` Flow Agent after a migrate, using the first enabled Flow Model. |
| 3 | Check that the Flow Agent `nakhoda/Nakhoda Analyst` exists and is enabled | Desk, `/app/flow-agent` | `Ask` starts only when this agent is enabled. |
| 4 | Pick the model for the agent | Nakhoda settings dialog > **AI Model** | Lets you change the model later without a migrate. |
| 5 | Give each person the **Flow User** role | User form | Ask refuses to start a session without it. |
| 6 | Set the **Request Quota** and **Quota Reset** | Nakhoda settings dialog > **AI Model** | Each Ask question that reaches the model counts against the quota. |
| 7 | Seed the semantic model (optional) | Nakhoda settings dialog > **Semantic Model** | Curated records improve how the agent understands your DocTypes. |
| 8 | Fill in the finance parameters (optional) | Nakhoda settings dialog > **Finance and reports** | Break-even, ROCE and the cost benchmarks on the intelligence dashboards read these values. |
| 9 | Ask a question | `/nakhoda` | Confirms the whole path. |

## 1. Add a Flow Model

Open `/app/flow-model` and create a record. The fields on the form are **Title**, **Model ID** (required), **Provider**, **Enabled**, **API Key**, **Base URL**, **Context Window**, **Embedding**, **Extra Params** and **Roles**. Check **Enabled** and save.

> **Unverified:** What the **Roles** field of a Flow Model restricts is defined by Frappe Flow, not by Nakhoda. Check the Frappe Flow documentation before you restrict a model to a role that your Ask users do not hold.

If you have not stored the provider's credentials yet, create a **Flow Provider** first (or fill the model's own **API Key** and **Base URL**), so the model can authenticate.

## 2. Run a migrate

The agent is declared by Nakhoda's `flow_agents` hook, but only when there is an enabled Flow Model at the time Frappe syncs agents. Frappe syncs them after a migrate and after an app install. If you add the first model after installing Nakhoda, run:

```bash
bench --site site1.local migrate
```

Until you do, Ask shows:

```
AI is not set up. Add a model under Flow settings, then run migrate.
```

The same migrate also queues the first semantic profile and creates the three scheduled executive-report triggers, which need an enabled Flow Model for the same reason.

## 3. Open the settings dialog

Open `/nakhoda` and select **Settings** at the bottom of the sidebar. The dialog opens over the page; it has no route of its own. One group, **Organization**, holds six tabs.

| Tab | What you do there |
|---|---|
| **General** | Set **Max Rows Returned** and **Result Cache TTL (Seconds)**, then **Save**. Below that, choose the **Query engine** (MariaDB or DuckDB), the **Maximum copy age (hours)**, **Apply** it, or **Rebuild now**. The Appearance control (Light, Dark, System) is stored in your browser only. |
| **AI Model** | Choose a Flow Model and select **Use for all agents**. Set **Quota Reset** and **Request Quota**, and read the **Quota this window** and **Last answer** tiles. |
| **Agents** | Switch each intelligence dashboard's agent on or off, choose its model, and write **Guidance** text for it. |
| **Finance and reports** | Set the executive report **Recipients**, the finance parameters and the cost benchmarks. |
| **Semantic Model** | See coverage, regenerate records, and edit a record by hand. |
| **Permissions** | Switch **Fail On Unreadable Columns**. |

The **AI Model** tab shows a **No model** badge and a link to `/app/flow-model` when the site has none. It also says that the AI Insights page and the forecasting models still use their own provider, which you set in the Desk under [Nakhoda Intelligence Settings](intelligence-settings.md).

## 4. Grant roles

Ask checks one role, **Flow User**, and refuses with this message when a person lacks it:

```
Ask needs the Flow User role. Ask your administrator to add it.
```

Give Flow User to every person who should ask questions. Nakhoda's own roles (Nakhoda Admin, Nakhoda User, Nakhoda Intelligence) control what a person can do with Nakhoda's records and the intelligence dashboards; see [Roles and permissions](roles-and-permissions.md) for the matrix and for what each role unlocks.

> **Note:** The repository's design notes (ADR 0002) record that the `Nakhoda Intelligence` role is not granted to anyone by default, and that every Ask user needs Flow User. Plan to grant both to the people who use the dashboards and Ask.

## 5. Set the quota

The quota is a count of questions per window. It protects your model bill, not your data.

| Setting | Meaning |
|---|---|
| **Request Quota** | Questions allowed in one window. `0` means no cap. Default 100. |
| **Quota Reset** | **Disabled**, **Daily**, **Weekly** or **Monthly**. The window is evaluated when the quota is read, and a daily job resets the counter as a backstop. **Disabled** means the counter never resets. Default Daily. |

A verified query never counts against the quota. When the quota is spent, Ask shows `The AI question limit for this period is used up.` and verified queries keep working.

## 6. Seed the semantic model (optional)

Ask does not need this step. For every question it derives table and column descriptions from your DocType metadata. The **Semantic Model** tab holds the curated layer on top: one record per DocType with a description, synonyms and per-column synonyms, so the agent can map "customers" or "debtors" onto the right DocType.

1. Open the **Semantic Model** tab. The tiles show **Documents used**, **Modelled**, **Written by hand** and **With synonyms**.
2. Select **Regenerate**, then **Seed every used document**. This queues a background job that creates a record for each DocType that has rows, or reporting counts, excluding Nakhoda's own DocTypes.
3. Wait for the job, then reopen the tab. **Refresh described documents** (the other menu item) refreshes records that already exist.

A freshly installed site shows **Nothing modelled yet. Regenerate → Seed every used document.** until the job finishes. Regeneration never overwrites a record you edited by hand. Only a Nakhoda Admin or System Manager can regenerate or save a record.

## 7. Ask your first question

1. Open `/nakhoda`. The first page is **Ask**.
2. Type a question about data you have access to, for example "How many Sales Invoices were created last month?", and send it.
3. Wait for the answer. The agent finds tables, runs a pipeline as you and returns text, a table of up to 100 rows, and sometimes a chart.

If the answer says it cannot see a table, your role does not let you read it. That is the permission model working, not a fault. See [Roles and permissions](roles-and-permissions.md#how-a-question-is-restricted).

### Errors you can see

| Message | Cause | Fix |
|---|---|---|
| `Ask a question.` | The question was empty. | Type a question. |
| `AI is not set up. Add a model under Flow settings, then run migrate.` | The `Nakhoda Analyst` agent does not exist or is disabled. | Steps 1 to 3. |
| `The AI question limit for this period is used up.` | The quota is spent. | Raise **Request Quota** or wait for the window to reset. |
| `Ask needs the Flow User role. Ask your administrator to add it.` | The person lacks Flow User. | Step 4. |

Ask does not check **Enable AI** on [Nakhoda Settings](settings.md). It checks the agent, the quota and the role.

## Related pages

- [Nakhoda Settings](settings.md)
- [Nakhoda Intelligence Settings](intelligence-settings.md)
- [Roles and permissions](roles-and-permissions.md)
