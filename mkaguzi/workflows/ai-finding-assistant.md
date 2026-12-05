---
title: AI finding assistant
order: 120
---

Mkaguzi uses an AI model in two places on the [Audit Finding](../reference/audit-finding.md): the **Finding Assistant**, a pair of dialogs that turns an auditor's observation into a draft finding, and the **AI review**, which reads a saved finding and writes a second opinion into the **AI Review** tab. This page describes how a user starts each, what text is sent to the model, what is written back, how a severity mismatch is flagged, and which settings must be in place. The provider settings themselves (provider, URL, key, models) are documented on [Agents and Ollama](agents-and-ollama.md) and [Mkaguzi Settings](../getting-started/mkaguzi-settings.md).

The assistant never saves anything on its own account: the draft dialogs insert a record only when you choose **Create Finding**, and the review changes only the AI fields listed in Part 3. The AI never changes **Risk Rating** or **Severity**.

## Goal

By the end of this procedure you can:

- create a draft finding with the five "5C" sections from an observation, with or without AI refinement;
- read, and re-run, the AI review of a finding;
- recognise the severity mismatch flag and who is notified;
- test the AI connection from Mkaguzi Settings.

## Prerequisites

- You can create Audit Findings: Chief Audit Executive, Audit Manager, Auditor or System Manager. The create step checks the Audit Finding create permission and stops with the usual permission error otherwise. See [Roles and permissions](../getting-started/roles-and-permissions.md).
- An [Audit Universe](../reference/audit-universe.md) entry exists for the area the finding is about; the dialog requires one.
- For AI refinement and AI review, **Enable AI Review** is ticked in [Mkaguzi Settings](../reference/mkaguzi-settings.md) and a provider is configured. Without it, the draft dialogs still work and give a template-based draft; the review does nothing.
- Optional: a [Finding Template](../reference/finding-template.md) for the issue type. See [Findings and corrective actions](findings-and-corrective-actions.md#part-2-use-templates).
- Re-running a review needs write permission on Audit Finding.

### Settings that must be in place

Open **Mkaguzi Settings**, tab **AI Review**.

| Setting | Needed for |
|---|---|
| Enable AI Review | Everything on this page except the template-based draft. This is the only setting the draft dialog itself checks. |
| AI Provider | `ollama_cloud` (Ollama Cloud) or `ollama` (your own server). |
| Ollama Base URL | Must start with `http://` or `https://` (for example `https://ollama.com`). |
| Ollama API Key | Required for the cloud provider. |
| Ollama Model | Required when AI is enabled. |
| Ollama Fallback Models | Optional extra models, tried in order after the primary. |
| Max Tokens, Temperature | Optional. The draft dialog uses the setting, else 2048 tokens and 0.3; the review uses the setting, else 1024 tokens and 0.3. |
| Max Findings per Agent Run, Minimum Severity for Review, Review Prompt Template | Apply to the automatic review after an agent run (Part 3). |
| Notify on Severity Mismatch, Notification Roles (comma-separated) | Control the mismatch email (Part 3). |

When you save the settings, these checks apply:

| Message | Fix |
|---|---|
| `Ollama Base URL must start with http:// or https:// (e.g. https://ollama.com)` | Enter the full address with scheme. |
| `Ollama API Key is required when AI Review is enabled with Ollama Cloud` | Enter the key or untick Enable AI Review. |
| `Ollama Model is required when AI Review is enabled` | Enter a model name. |
| `Temperature must be between 0 and 2` | Use a value from 0 to 2. |
| `Max Tokens must be greater than 0` | Use a positive number. |
| `Max Findings per Run must be greater than 0` | Use a positive number. |

## Part 1: Draft a finding with the Finding Assistant

### 1. Open the dialog

Open the **Internal Audit** workspace, then **Findings** > **Audit Finding** to reach the list. Choose **Actions** > **AI Draft**. If the script has not loaded you see `Finding Assistant not loaded. Try refreshing.`; refresh the browser page. The dialog script is loaded on every desk page.

### 2. Describe the observation

The dialog **AI Finding Draft** has these fields:

| Field | Required | Notes |
|---|---|---|
| Audit Area | Yes | Link to Audit Universe. Description: "Select the audit area this finding relates to." |
| Observation | Yes | What you saw, in your words. |
| Evidence Notes | No | |
| Severity | Yes | Critical, High, Medium, Low; default Medium. |
| Finding Template (optional) | No | Link to Finding Template. Description: "Leave blank to auto-generate without a template." |
| Engagement Reference (optional) | No | Link to an [Audit Engagement](../reference/audit-engagement.md). |

Choose **Generate Draft**. While it runs the screen shows `Generating draft…`. The draft is built on the server and nothing is saved.

> **Unverified:** the **Audit Area** value passed to the draft is the record name of the Audit Universe entry (for example `IIA-AU-00001`, from its naming series), because the link field is not configured to show a title. Expect that record name, not the entity's descriptive name, to appear in the draft title and in the default Criteria and Consequence text. Open the dialog on your site and check.

### 3. What the template draft contains

The draft is always built from text rules first, even when AI is switched off.

| Part | Content |
|---|---|
| Finding Title | `<hint>: <first sentence of the observation, up to 80 characters>`. The hint is the template name when a template is chosen (the Audit Area when the template has no name), otherwise the Audit Area. If both are empty the title falls back to `Audit Finding`. |
| Finding Category, Risk Category | From the template; otherwise Control Deficiency and Operational. |
| Severity and Risk Rating | Both are set to the Severity you chose in the dialog (an unknown value becomes Medium). The template's Suggested Severity is not used. |
| Condition | The template's Condition Template text (if any), then `Observation:` with your text, then `Evidence:` with your notes when given. |
| Criteria | The template's Criteria Template text, else a default that names the audit area, the COSO Internal Control - Integrated Framework and IIA Standards 2200 and 2300. |
| Cause | The template's Cause Template text, else a default that says the root cause is to be determined and lists four preliminary indicators (policy documentation, training or awareness, monitoring and supervision, system controls). |
| Consequence | The template's Consequence Template text, else a default sentence that depends on the Severity. |
| Recommendation | The template's Recommendation Template text, else a default four-step text (document the policies, train staff, add monitoring controls, report quarterly to the Audit Committee until verified closed). |

The template's Usage Count and Last Used do not change.

### 4. What AI refinement does

When **Enable AI Review** is ticked, the server then asks the configured model to refine the five sections. This runs inside the same request, so the dialog waits for the model; each model attempt has a 180 second timeout.

**What is sent.** One request to the provider you configured (Ollama Cloud at the Base URL with your key, or your own Ollama server):

- a system prompt: `You are an internal audit assistant. Refine the provided 5C audit finding draft (Condition, Criteria, Cause, Consequence, Recommendation) to be precise, evidence-based, professional, and aligned with IIA Standards. Keep HTML structure intact. Return JSON only with keys: condition, criteria, cause, consequence, recommendation.`
- a user prompt made of `Audit area:`, `Observation:` and `Evidence:` with your text, and `Current draft:` followed by the whole template draft as JSON (title, categories, severity, risk rating and the five sections);
- the temperature and maximum tokens from the settings.

No other record, ledger or user data is added.

**What is used.** The reply may be wrapped in a code fence; the fence is removed. Only the keys `condition`, `criteria`, `cause`, `consequence` and `recommendation` with non-empty text replace the draft's sections. Title, categories, Severity and Risk Rating are never changed by the model.

**Which model answers.** The primary model (**Ollama Model**, else `kimi-k2`) is tried first, then each fallback. For a local server, models listed by the server's `/api/tags` are appended. If the standard endpoint returns empty content, the server's native chat endpoint is tried.

**When it fails.** The draft is returned unchanged and the dialog shows no message: provider failures are returned to the assistant as text beginning `[AI_ERROR] `, which cannot be read as JSON, and any exception is written to the **Error Log** with the title `finding_assistant LLM augmentation failed`. You cannot tell from the dialog whether the AI changed the text, so read the draft. The provider messages you may find in the Error Log or Agent Execution Log are `<provider> is not enabled. Please configure it in Mkaguzi Settings.`, `No AI models are configured.`, `Model '<model>' not found at <base url>.`, `Ollama error (HTTP <code>): ...`, `Cannot connect to Ollama at <base url>.`, `Ollama timeout for model <model>.` and `All AI models are temporarily unavailable.`

### 5. Review and create the finding

The second dialog, **Review Draft Finding**, opens with the draft.

| Field | Notes |
|---|---|
| Finding Title | Required. |
| Finding Category, Risk Category, Severity | Editable. |
| Condition (What was found), Criteria (What should be), Cause (Why it happened), Consequence (Impact), Recommendation | Rich text; edit freely. |

There is no Risk Rating field in this dialog. The Risk Rating keeps the value from the first dialog, so changing **Severity** here changes only Severity. The Engagement Reference you gave in the first dialog is kept.

Choose **Back** to return to the first dialog, or **Create Finding**. The server accepts only these values from the dialog: Finding Title, Finding Category, Risk Category, Risk Rating, Severity, Condition, Criteria, Cause, Consequence, Recommendation, Engagement Reference and Risk Area; empty values are dropped. **Finding Status** is set to Open. The finding is inserted with your own permissions, so the normal validation and workflow rules apply.

On success you see the alert `Finding <name> created.`, the list refreshes, and the dialog asks `Open the new finding?`. On failure a dialog titled `Could Not Create Finding` shows the reason. Server messages you may see: `Invalid draft JSON: <detail>`, `Finding title is required`, and the usual mandatory-field messages.

**Notes.** The dialog does not carry the Audit Area you picked or a Risk Area onto the finding, so set **Risk Area** on the **Risk** tab yourself. Likelihood, Impact, Responsible Person, Responsible Department and Target Completion Date are not in the dialog; complete them on the finding (see [Findings and corrective actions](findings-and-corrective-actions.md)). The server method `list_matching_templates` is available for your own integrations.

## Part 2: Create the same finding without AI

With **Enable AI Review** off, Part 1 works unchanged: you get the template-based draft only, with no model call. Nothing else needs to be configured.

## Part 3: AI review of a saved finding

### 1. How a review starts

| Trigger | Detail |
|---|---|
| After an agent run | When an [agent](agents-and-ollama.md) run produces findings, a background job reviews them (queue `long`, 600 second limit). It reviews at most **Max Findings per Agent Run** (default 20) findings whose **Risk Rating** meets **Minimum Severity for Review**: All reviews everything, Medium includes Medium, High and Critical, High includes High and Critical, Critical only Critical. When it ends it appends `AI Review: X/Y findings reviewed successfully` to the Agent Execution Log's execution details. |
| Re-run AI Review | On a finding form, the button **Re-run AI Review** (group **AI Review**). |

The review does not start when a user saves a finding by hand.

### 2. Re-run a review

Open a finding whose **AI Review Status** is **Reviewed** or **Failed**. Choose **AI Review** > **Re-run AI Review** and confirm `Are you sure you want to re-run AI review for this finding?`. The server needs write permission on Audit Finding (otherwise `Not enough permissions to trigger AI review`), queues the job (queue `long`, 300 second limit) and shows `AI review queued for finding <name>`. Reload the form after a minute or two.

**Notes.** The button is shown when **AI Review Status** is Reviewed or Failed. A finding you created by hand has an empty status, and a finding created by an agent starts at Pending, so the button appears after a review has finished.

> **Unverified:** when **Enable AI Review** is off, the single-finding job raises `AI Review is disabled` before it writes anything, so the finding is not changed and no Failed status is recorded. The message appears only in the background job's error log.

The review job checks before it calls the model: `AI Review is disabled`, or `Ollama Cloud API key not configured` for the cloud provider with no key.

### 3. What is sent to the model

One request per finding, to the configured provider (`https://ollama.com` for cloud, your own server for the local provider). The prompt is the **Review Prompt Template** setting when filled; otherwise a built-in prompt that begins `You are an expert internal auditor. Analyze this audit finding and return ONLY valid JSON with these keys: ...` and asks for four items: `severity_assessment` (with `rating` and `justification`), `root_cause_analysis`, `recommendation_refinement` and `risk_narrative`.

Only nine fields of the finding are inserted: Finding Title, Finding Category, Risk Rating, Condition, Criteria, Cause, Consequence, Recommendation and Financial Impact. HTML is removed, each text field is cut to 2,000 characters, and when the total passes 10,240 characters each text field is cut to 500. Ledger, journal and user data are not sent.

A custom prompt can use these placeholders: `{finding_title}`, `{finding_type}` (the Finding Category), `{severity}` (the finding's Risk Rating), `{condition}`, `{criteria}`, `{cause}`, `{consequence}`, `{recommendation}`, `{financial_impact}`, and the aliases `{corrective_action}`, `{current_severity}`, `{risk_score}`, `{finding_description}`, `{impact}` and `{title}`. A placeholder the system does not know is replaced with an empty string.

### 4. What is written back

On success the job saves these fields on the finding:

| Field | Value |
|---|---|
| AI Review Status | Reviewed |
| AI Reviewed On | Now |
| AI Model Used | The name of the configured primary model (not necessarily the model that answered, if a fallback was used). |
| AI Review Notes | The raw reply. |
| AI Severity Suggestion | `severity_assessment.rating` (or `level`) from the reply; if the reply is plain text, the first of Critical, High, Medium or Low found in it, else the first 50 characters. |
| AI Root Cause Analysis | `root_cause_analysis`, else `risk_analysis`, else `cause_analysis`. |
| AI Recommendation Refinement | `recommendation_refinement`, else `action_priority`, else `corrective_action`. |
| AI Risk Narrative | `risk_narrative`, else `additional_context`, else `completeness_check`. A free-text reply is stored as both the notes and the narrative (first 2,000 characters). |
| Severity Mismatch | See below. |

Keys in the reply are matched without regard to case, with spaces and hyphens read as underscores. The review never changes **Risk Rating** or **Severity**. The save runs without the user's permission check, so the normal finding rules run, including the overdue and follow-up calculations described in [Findings and corrective actions](findings-and-corrective-actions.md).

If the reply starts with `[AI_ERROR]` or is empty, **AI Review Status** becomes **Failed**, **AI Review Notes** becomes `AI Review failed: <reason>`, and an Error Log entry titled `AI Finding Review Error` is written.

### 5. Read the AI Review tab

Open the finding and choose the **AI Review** tab. All fields are read-only: AI Review Status, AI Severity Suggestion, Severity Mismatch, AI Model Used, AI Reviewed On, AI Risk Narrative, AI Root Cause Analysis, AI Recommendation Refinement and the raw AI Review Notes, in the sections Assessment, Risk Narrative, Analysis and Raw AI Response. The tab is shown on every finding, including findings with no review.

The form header shows an indicator `AI Review: <status>` (Pending orange, Reviewed green, Failed red, Skipped grey). When there is a mismatch it also shows a red indicator `⚠️ Severity Mismatch: Agent (<risk rating>) vs AI (<ai severity suggestion>)`.

On the **Closure & History** tab, the **Agent Information** section shows **Source Agent** (Financial, Risk, Compliance), **Auto Generated** and **Agent Execution Log** for findings that an agent created.

### 6. The severity mismatch flag

**Severity Mismatch** is ticked when **AI Severity Suggestion** differs, ignoring letter case, from the finding's **Risk Rating**. It compares with Risk Rating, not with the separate Severity field; otherwise it is cleared.

When it is ticked and **Notify on Severity Mismatch** is on, the system:

- sends an email to every enabled user who holds a role listed in **Notification Roles (comma-separated)** (default `Audit Manager,System Manager`). The subject is `⚠️ AI Severity Mismatch: <finding ID>`, using the finding's **Finding ID** rather than the record name. The body lists the title, **Agent Severity** (the Risk Rating), **AI Suggested Severity**, **Source Agent** and a **View Finding** link;
- sends an SMS to those users' mobile numbers through SMS Settings: `Mkaguzi Alert: Finding <finding ID> severity mismatch - Agent: <risk rating>, AI: <suggestion>. Review required.`

Delivery failures are logged as `AI Notification Error`. If the roles list is empty, nothing is sent. The mismatch is a prompt for a human decision: change the Risk Rating or Severity yourself if you agree with the AI.

## Part 4: Test the AI connection

1. Open **Mkaguzi Settings**.
2. Choose **Test AI Connection** (you need read permission on Mkaguzi Settings). The screen freezes with `Testing AI provider connection...`.
3. The test sends one chat request with a maximum of 8 tokens to the first configured model.
4. The result is a dialog **Connection Successful** with `Ollama connected at <base url> (model: <model>)`, or **Connection Failed** with the provider's message. If the call cannot be made at all, the message is `Failed to reach the AI provider.`

## How to verify it worked

1. With AI on and the connection test successful, open the finding list and use **Actions** > **AI Draft** with an Audit Area, an Observation and Severity High. In **Review Draft Finding**, check that Title, Condition, Criteria, Cause, Consequence and Recommendation are filled and that no field says Risk Rating.
2. Choose **Create Finding**. The alert `Finding <name> created.` appears and the new finding has **Finding Status** Open and the Severity you chose.
3. For a review, run an agent that produces findings, or open an agent-created finding in Reviewed or Failed status and use **AI Review** > **Re-run AI Review**. After the job, **AI Review Status** is Reviewed, **AI Reviewed On** has a time, and the AI fields are filled.
4. If **AI Severity Suggestion** differs from **Risk Rating**, the red mismatch indicator shows and the notified roles have the email in the Email Queue.
5. For a failure, open the **Error Log** and look for `AI Finding Review Error` or `finding_assistant LLM augmentation failed`.

## Common errors

| Message | Where | Cause and fix |
|---|---|---|
| `Finding Assistant not loaded. Try refreshing.` | Finding list | The dialog script is not loaded. Refresh the browser page. |
| `Draft Generation Failed` (dialog) | AI Draft | The server rejected the request, for example a permission or required-field problem; the dialog shows the reason. |
| `Invalid draft JSON: <detail>` / `Finding title is required` | Create Finding | The draft sent to the server is damaged or has no title. Reopen the dialog and generate again. |
| `Could Not Create Finding` (dialog) | Create Finding | Missing permission or a required field; read the reason shown. |
| `Not enough permissions to trigger AI review` | Re-run AI Review | You do not have write permission on Audit Finding. |
| `Ollama Cloud API key not configured` / `AI Review is disabled` | Review job | Fill the API key or tick Enable AI Review in Mkaguzi Settings. |
| `Connection Failed` | Test AI Connection | Read the provider message: wrong URL, model missing (`Model '<model>' not found at <base url>.`), or the server not reachable (`Cannot connect to Ollama at <base url>.`). |
| Draft text looks unchanged although AI is on | AI Draft | The model failed or returned text that is not JSON; the template draft is returned without a message. Check the Error Log. |

## Related pages

- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Follow-up and closure](follow-up-and-closure.md)
- [Agents and Ollama](agents-and-ollama.md)
- [Continuous monitoring](continuous-monitoring.md)
- [Mkaguzi Settings](../getting-started/mkaguzi-settings.md)
- [Audit Finding](../reference/audit-finding.md), [Finding Template](../reference/finding-template.md), [Agent Execution Log](../reference/agent-execution-log.md)
