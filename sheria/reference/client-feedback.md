---
title: Client Feedback
order: 190
---

A **Client Feedback** record holds a client's ratings and comments about a service or case. Clients can read and create their own. See [Client intake and services](../workflows/client-intake-and-services.md#4-client-feedback).

![Client Feedback form](../images/client-intake-and-services-05-client-feedback.png)

Statuses: Submitted, Reviewed, Acknowledged. **AI > Run AI Review** fills the *AI Sentiment*, *AI Themes*, *AI Summary* and *AI Suggested Response* fields for a staff member to review.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Client | `client` | Link | Yes | Links to `Customer`. |
| Service Request | `service_request` | Link |  | Links to `Service Request`. |
| Legal Case | `legal_case` | Link |  | Links to `Legal Case`. |
| Overall Rating | `overall_rating` | Rating |  |  |
| Communication Rating | `communication_rating` | Rating |  |  |
| Timeliness Rating | `timeliness_rating` | Rating |  |  |
| Value Rating | `value_rating` | Rating |  |  |
| Is Anonymous | `is_anonymous` | Check |  |  |
| Feedback | `feedback_text` | Text |  |  |
| Status | `status` | Select |  | Options: `Submitted`, `Reviewed`, `Acknowledged`. Default: `Submitted`. |
| Response | `response_text` | Text |  |  |
| AI Review Status | `ai_review_status` | Select |  | Options: `Pending`, `Reviewed`, `Failed`. Read-only. |
| AI Sentiment | `ai_sentiment` | Select |  | Options: `Positive`, `Neutral`, `Negative`. Read-only. |
| AI Model Used | `ai_model_used` | Data |  | Read-only. |
| AI Reviewed On | `ai_reviewed_on` | Datetime |  | Read-only. |
| AI Themes | `ai_themes` | Small Text |  | Read-only. |
| AI Summary | `ai_summary` | Small Text |  | Read-only. |
| AI Suggested Response | `ai_suggested_response` | Text |  | Read-only. |
| AI Review Notes (raw) | `ai_review_notes` | Text Editor |  | Read-only. |

## Naming and type

- DocType: `Client Feedback` (module Client Services), standard.
- Naming: `hash`.
- Linked DocTypes: `Customer`, `Service Request`, `Legal Case`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Client | Yes |  | Yes |  |  |
