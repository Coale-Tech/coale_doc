---
title: Legal advisory
order: 140
---

Legal advisory covers three kinds of non-litigation work: **conveyancing** (property transactions), **legal opinions** (written advice with a version history) and **legislative drafts** (bills, acts, amendments and regulations). Each has its own record, described in [Conveyancing Request](../reference/conveyancing-request.md), [Legal Opinion](../reference/legal-opinion.md) and [Legislative Draft](../reference/legislative-draft.md).

## Goal

- Take a property transaction from request to registration with a vetting checklist.
- Write a legal opinion and keep every earlier wording.
- Draft legislation and keep an amendment history.

## Prerequisites

- You hold the Lawyer, Legal Admin or System Manager role. See [Roles and permissions](../getting-started/roles-and-permissions.md) and the permissions table on each reference page for what each role may do.
- For conveyancing: the client exists as a **Customer**.
- In the Sheria web app, these records are under **Legal Advisory** in the sidebar: **Legislative Drafts**, **Legal Opinions**, **Conveyancing Requests**. In Desk, type the DocType name in the search bar.

## Part 1: Conveyancing

### 1. Open a request

1. In the Sheria web app choose **Conveyancing Requests**, then **New** (or in Desk go to `/desk/conveyancing-request/new`).
2. Choose **Transaction Type** (Sale, Purchase, Lease, Transfer, Mortgage or Subdivision), the **Client**, the **Assigned Lawyer**, and describe the property. Add the **Title Deed Number**, **County**, **Land Registry**, **Estimated Value** and **Target Completion Date**.
3. Save.

   ![A Conveyancing Request in Desk](../images/conveyancing-request-01-form.png)

The request starts with status **Request Received** and a vetting checklist of eight standard items: title search, encumbrance check, rates clearance, land rent clearance, stamp duty computation, ID/KYC verification, mutation or land control board consent, and approval of charge.

### 2. Work the checklist

1. Open the request in the Sheria web app and go to the **Vetting Checklist** tab to see each item, who completed it and when.

   ![The Vetting Checklist tab](../images/legal-advisory-02-conveyancing-checklist.png)

2. To tick items, choose **Edit** (the form lists the items with checkboxes), tick the ones that are done, add or remove items as the matter needs, and save. In Desk, tick the **Completed** box in the **Checklist** table.
3. The **Overview** tab shows the progress bar and **Checklist Completion** percentage.

   ![The Overview tab of a conveyancing request](../images/legal-advisory-01-conveyancing-overview.png)

Ticking an item records who ticked it and when; unticking clears both.

### 3. Move the matter forward

Set **Status** as the matter progresses: Under Vetting, Documents Prepared, Pending Registration, Registered, Completed, or Rejected. The Sheria web app and Desk accept any status.

If you want the checklist enforced, call `sheria.legal_advisory.api.advance_conveyancing_status(name, new_status)` instead (from a script or the API). It refuses Pending Registration, Registered and Completed until the checklist is complete, with the messages `Cannot move to Registered: vetting checklist is empty.` or `Cannot move to Registered: 3 checklist item(s) are incomplete (...)`. When the status becomes Registered it sets **Registration Confirmed On** to today.

![The Conveyancing Request list in Desk](../images/conveyancing-request-02-list.png)

## Part 2: Legal opinions

### 1. Write the opinion

1. In the Sheria web app choose **Legal Opinions**, then **New** (or `/desk/legal-opinion/new`).
2. Enter the **Title**, **Requested By**, **Practice Area**, the optional **Legal Case** and **Contract**, tags, and the **Content**. Save.
3. In Desk, add rows to **Cross References** to point at related cases, contracts, legislative drafts or other opinions, with a note on how they relate.

   ![A Legal Opinion in Desk](../images/legal-opinion-01-form.png)

   ![A Legal Opinion in the Sheria web app](../images/legal-advisory-03-opinion-detail.png)

### 2. Revise it

1. Edit the **Content** and save. Each time the content changes, the **Current Version** goes up by one and the earlier text is stored as a Legal Opinion Version.
2. To take a snapshot without changing the text, call `sheria.legal_advisory.api.create_legal_opinion_version(name, amendment_summary)`.
3. Open a stored version in Desk at `/desk/legal-opinion-version`, filtered on the opinion.

Versions cannot be edited or deleted from the Sheria web app.

### 3. Find opinions

`sheria.legal_advisory.api.search_legal_opinions(query, tags, practice_area)` searches title, content and tags and returns up to 100 results. In Desk use the list filters:

![The Legal Opinion list](../images/legal-opinion-02-list.png)

Set **Status** to Under Review while a partner reads the draft and to Finalized when it is issued. Set it to Superseded when a newer opinion replaces it. The Android app labels Finalized as Issued.

## Part 3: Legislative drafts

1. In the Sheria web app choose **Legislative Drafts**, then **New** (or `/desk/legislative-draft/new`).
2. Choose **Draft Type** (Bill, Act, Amendment or Regulation), set **Jurisdiction**, **Sponsor**, **Title**, **Summary**, and paste the **Full Text**. Save.

   ![A Legislative Draft in Desk](../images/legislative-draft-01-form.png)

3. Move **Status** through Drafting, Internal Review, External Review, Tabled, Enacted or Withdrawn.
4. Each time you change the **Full Text** and save, **Current Version** goes up by one and a row holding the earlier text is added to **Amendment History**. Call `sheria.legal_advisory.api.create_legislative_draft_version(name, amendment_summary)` to add a row on demand.

   ![A Legislative Draft in the Sheria web app](../images/legal-advisory-04-draft-detail.png)

   ![The Legislative Draft list](../images/legislative-draft-02-list.png)

## What happens in the background

- A new Conveyancing Request receives the standard checklist, and **Checklist Progress** is recomputed on each save.
- A change of an opinion's content, or a draft's full text, creates the version row before the save completes, so the history cannot be skipped by editing through another screen.
- The version rows are created with internal permissions, so a user who can edit the opinion does not need create rights on the version DocType.

## Verify

- The conveyancing **Overview** shows the expected percentage after ticking items.
- The opinion's **Current Version** has increased and a Legal Opinion Version exists with the previous text.
- The draft's **Amendment History** lists a row for each change of the full text.

## Common errors and fixes

| Message | Fix |
|---|---|
| `Cannot move to {0}: vetting checklist is empty.` | Add checklist items, tick them, then call the method again. |
| `Cannot move to {0}: {1} checklist item(s) are incomplete ({2}).` | Tick the listed items. |
| `DocType Legal Opinion Version is read-only via the Sheria SPA` | Versions are history. Create a new snapshot with `create_legal_opinion_version` instead. |
| A new opinion shows no versions | The first save does not create a version; one appears after the content changes. |
