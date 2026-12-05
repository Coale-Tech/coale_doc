---
title: AI case reviewer
order: 80
---

The AI reviewers read a matter or a document and write an advisory summary, risk flags and suggested next steps next to it. They run in the background on Ollama (the cloud service or your own server), never change the record's business fields and never send anything to a client. This page explains how to switch them on, how reviews are triggered, how to read the result and how to fix a failed run. Provider and model setup is in [AI providers and models](../administration/ai-providers-and-models.md).

**Goal:** get a reviewed summary of a [Legal Case](../reference/legal-case.md) or [Case Hearing](../reference/case-hearing.md), and an AI-polished email draft, without leaving the form.

**Who can do it:** a user who can write to the record (reviews), a System Manager (settings).

> Reviews are advisory. Every prompt tells the model to give general guidance in a Kenyan context, not to invent case citations and to answer in JSON, but the output must be checked by a lawyer before anyone relies on it.

## Before you start

- AI Review is switched on in [Sheria Settings](../reference/sheria-settings.md) (`Enable AI Review`), with an Ollama API key (Ollama Cloud) or a base URL (local server), and a primary model. See [AI providers and models](../administration/ai-providers-and-models.md).
- You understand what is sent. The text of the record you review (case number, type, status, practice area, court, description, recent hearings, or the draft email) is sent to the provider you configured. With Ollama Cloud that is ollama.com; with a local server it stays on your network. Do not enable the feature if your engagement terms forbid sending matter details to a third party.
- The user has write permission on the record being reviewed.

## Steps

### 1. Check the AI Review settings

1. Open **Sheria Settings** (`/desk/sheria-settings`) and go to the **AI Review** tab.
2. Confirm that **Enable AI Review** is ticked, and that **AI Provider**, **Ollama Model** and **Ollama Fallback Models** are as intended.

![Sheria Settings, AI Review tab](../images/ai-providers-and-models-01-settings-ai-tab.png)

The **Temperature** is 0 by default (most repeatable output) and **Max Tokens** defaults to 1024 when blank.

### 2. Run a review on a Legal Case

1. Open a case, for example `/desk/legal-case/CASE-2026-00346`.
2. Click the **AI** menu in the toolbar and choose **Run AI Review**. If the case was reviewed before, the same item is called **Re-run AI Review**.
3. Confirm the dialog. The status changes to `Pending` (an orange indicator reading **AI Review: Pending**) and the job is queued on the `short` queue.

![AI menu on a Legal Case](../images/ai-case-reviewer-05-ai-menu.png)

You do not have to wait on the page. When the job finishes the form is reloaded automatically if you are still on it.

### 3. Read the result

1. On the case, open the **AI Review** tab.
2. Read **AI Summary**, **AI Risk Flags**, **AI Suggested Next Steps** and **AI Missing Info**. The raw model reply is kept under **AI Review Notes (raw)**, and the status, model name and time under **AI Review Status**, **AI Model Used** and **AI Reviewed On**.

![AI Review tab on a reviewed case](../images/ai-case-reviewer-02-case-ai-tab.png)

The reviewer writes only these AI fields. It does not touch the case status, parties, hearings or notes, and it does not update the case's **Last Modified** value.

### 4. Review a completed hearing

1. Open a Case Hearing whose status is `Completed`, for example `/desk/case-hearing/CH-03559`.
2. The **AI Review** tab holds an **AI Summary**, an **AI Client Update (draft)** (plain-language paragraph you can adapt) and **AI Next Steps**. The **Client Update Letter** print format uses the client update and next steps.

![AI Review tab on a Case Hearing](../images/ai-case-reviewer-04-hearing-ai-tab.png)

The hearing prompt also includes the client's name, the judge, attendees and the hearing notes.

### 5. Enhance an email draft with AI

1. On a Legal Case choose **Email** > **Send Email** to open the composer, and write your draft.
2. Click **Enhance with AI** in the composer's action row. The draft is replaced by a polished version; read it before sending.

The same enhancement is available as `sheria.ai.email_assistant.enhance_email` and in the web app's email area (AI Enhance).

This action only returns text: it never sends the email. It needs read permission on the case (or write permission on Legal Case when no case is given). The draft (up to 6,000 characters), the subject and the case type (used for tone only) are sent to the provider. If the draft is empty you get `Write a draft first, then enhance it with AI.`

### 6. Other documents

The same **AI** menu and status indicator exist on **Consultation**, **Client Feedback** and **Legal Document Template** forms. Contract reviews are started from the web app (see below).

| Document | What the review writes | Notes |
|---|---|---|
| Legal Case | Summary, risk flags, suggested next steps, missing information | Sends the last 10 hearings (date, status, outcome). |
| Case Hearing | Summary, client update, next steps | Runs automatically when a hearing is completed. |
| Consultation | Summary, key issues, action items, suggested follow-up | Manual only. |
| Client Feedback | Sentiment (Positive, Neutral, Negative), themes, summary, suggested response | Manual only. |
| Legal Document Template | Summary, risk flags, missing clauses, suggested improvements | Sends up to 5,000 characters of the template and its merge fields. |
| Contract | Summary, key terms, risk flags, missing clauses, redline suggestions | Compares the clauses with the Contract Type's standard clauses. The **Run AI Review** button is in the web app's contract page, not in Desk. |

## What happens in the background

- **Automatic reviews.** When a Legal Case is created, a review is queued after the transaction commits. When a Case Hearing is saved with status `Completed`, a review is queued on every such save, and each run replaces the previous output. When a Contract or a Contract Version is created, a contract review is queued, but only if AI Review is enabled. Imports (Data Import and scripts that set the import flag) never trigger the case and hearing reviews.
- **Manual reviews** set the status to `Pending` and queue the job. They check write permission first and throw `Not enough permissions to run AI review` otherwise.
- **The call.** Ollama receives a system prompt (the advisory disclaimer plus the task) and the record data as JSON, with temperature and token limit from the settings. Models are tried in order: the primary model, then each fallback, until one returns text. HTML is stripped from long text fields and clipped (for example case descriptions to 3,000 characters).
- **The result.** If the reply is valid JSON, the fields are filled and the status becomes `Reviewed`. If it is not valid JSON, the status is still `Reviewed` but only **AI Review Notes (raw)** (the reply, up to 100,000 characters) is filled. **AI Model Used** shows the model chosen as primary in Sheria Settings, even when a fallback answered.
- **Failures.** The status becomes `Failed` and **AI Review Notes (raw)** reads `AI Review failed: <reason>`.
- **When AI Review is disabled** the automatic Legal Case and Case Hearing jobs still run and mark the record `Failed` with `AI Review failed: AI Review is disabled in Sheria Settings`. Contract reviews are skipped silently. Turn the setting on before you create data you want reviewed.

![A case whose AI review failed](../images/ai-case-reviewer-03-case-ai-failed.png)

## Verify

1. After step 2, the indicator moves from **Pending** to **Reviewed** (green) within a minute or two. The first call to a cloud model can take longer.
2. **Reviewed On** shows the current time and **Summary** is not empty.
3. In **Sheria Settings**, the **AI** menu has **Test AI Connection** (save the form first) to check the provider independently of any record.

## Common errors

| Message or symptom | Cause | Fix |
|---|---|---|
| `AI Review is disabled in Sheria Settings` | **Enable AI Review** is off. | Enable it in Sheria Settings, then re-run. |
| `Ollama is not enabled. Configure it in Sheria Settings.` | Provider unknown, or Ollama Cloud selected without an API key. | Add the key, or set the provider. |
| `Cannot connect to Ollama at <url>.` | Wrong base URL, server down or network blocked. | Check the URL and connectivity from the server. |
| `Ollama timeout for model <model>.` | The model did not answer within 180 seconds. | Retry, choose a faster primary model or add fallbacks. |
| `Model '<model>' not found at <url>.` | The model tag does not exist at that provider. | Correct the tag in [Ollama Model](../reference/ollama-model.md). |
| `Ollama error (HTTP <code>): ...` | The provider rejected the request (for example invalid key or quota). | Read the HTTP code; fix the key or plan. |
| `No AI models are configured.` | No primary model and no fallbacks. | Set **Ollama Model** in settings. |
| `Not enough permissions to run AI review` | You lack write permission on the record. | Ask a Legal Admin or the assigned lawyer. |
| Status stays `Pending` | The background worker for the `short` queue is not running. | See [Troubleshooting](../administration/troubleshooting.md). |

The full list of settings-validation messages is in [Error messages](../administration/error-messages.md).

> **Requires external service configuration:** an Ollama server or an Ollama Cloud key. The sample review text in the screenshots is labelled `[Sandbox sample]`.

## Related pages

- [AI providers and models](../administration/ai-providers-and-models.md)
- [AI and voice internals](../developer/ai-and-voice-internals.md)
- [Matter lifecycle](matter-lifecycle.md), [Hearings and reminders](hearings-and-reminders.md), [Contracts](contracts.md)
- [Ollama Model](../reference/ollama-model.md), [Sheria Settings](../reference/sheria-settings.md)
