---
title: Stakeholder Survey
order: 390
---

A Stakeholder Survey is one stakeholder's feedback on the quality of an audit engagement: a 1 to 5 overall satisfaction rating, optional ratings per question and dimension, a recommendation answer and open comments. It supports the IIA requirement to gather stakeholder feedback. Auditees and other stakeholders submit it from the public web form, and the quality assurance team reviews it; low scores flag the response for Chief Audit Executive review.

**Module:** Audit. **Kind:** tracks changes.

![Stakeholder Survey list view with a sample record](../images/stakeholder-survey-01-list.png)

![Stakeholder Survey form, Details tab with sample data](../images/stakeholder-survey-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-SS-.YYYY.-.#####`.

Title field: `survey_title`.

Search fields: `survey_title,engagement_reference,respondent_role`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-SS-.YYYY.-.#####` | `IIA-SS-.YYYY.-.#####` | Series `IIA-SS-.YYYY.-.#####` (mandatory, defaulted). |
| **Survey Title** | `survey_title` | Data | v |  |  | List view. |
| **Engagement Reference** | `engagement_reference` | Link |  |  | -> [Audit Engagement](audit-engagement.md) | Engagement being evaluated Link to the Audit Engagement being evaluated; mandatory on the web form, optional in the desk. List view. List filter. |
| **Auditee Department** | `auditee_department` | Link |  |  | -> `Department` | Link to a Department; not on the web form. List filter. |
| **Respondent Name** | `respondent_name` | Data |  |  |  | Optional — leave blank for anonymous Optional; cleared automatically for anonymous surveys. The web form does not ask for it. |
| **Respondent Role** | `respondent_role` | Select |  |  | `Process Owner`, `Department Head`, `C-Suite Executive`, `Audit Committee`, `External Auditor`, `Other` | Process Owner, Department Head, C-Suite Executive, Audit Committee, External Auditor or Other. List filter. |
| **Submission Date** | `submission_date` | Date | v | `Today` |  | List view. |
| **Anonymous** | `anonymous` | Check |  | `0` |  | When ticked, Respondent Name is wiped on save. |

### Ratings - Ratings (1-5 scale)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Responses** | `responses` | Table |  |  | -> `Survey Response Item` (child table) | Per-question ratings; each row needs Question Code, Question, Dimension and Rating. |

### Ratings - Overall

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Overall Satisfaction Score** | `overall_satisfaction_score` | Rating | v |  | 5 | 1=Very Dissatisfied, 5=Very Satisfied Mandatory 1 to 5 star rating; a value of 2 or less escalates the survey. |
| **Would Recommend Audit Team** | `would_recommend_audit_team` | Select |  |  | `Strongly Agree`, `Agree`, `Neutral`, `Disagree`, `Strongly Disagree` |  |
| **Average Score** | `average_score` | Float |  |  |  | Auto-computed mean of all rating items Read-only mean of response ratings, 2 decimals. Read-only. |

### Feedback - Open Feedback

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **What Worked Well** | `what_worked_well` | Text Editor |  |  |  |  |
| **Areas for Improvement** | `areas_for_improvement` | Text Editor |  |  |  |  |
| **Other Comments** | `other_comments` | Text Editor |  |  |  |  |

### Internal Use - Internal Use

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Status** | `status` | Select |  | `New` | `New`, `Under Review`, `Responded`, `Closed` | New, Under Review, Responded or Closed; manual. List view. List filter. |
| **Reviewed By** | `reviewed_by` | Link |  |  | -> `User` | Manual user link for the reviewer. |
| **Review Notes** | `review_notes` | Text Editor |  |  |  |  |
| **Escalated** | `escalated` | Check |  | `0` |  | Flagged for CAE review Set automatically for low scores; flags the survey for CAE review. |

## Child tables

### Survey Response Item

Child table in field `responses` (**Responses**).

One row in the Responses table of a [Stakeholder Survey](stakeholder-survey.md): one question with its code, dimension, a 1 to 5 rating and an optional comment.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Question Code** | `question_code` | Data | v |  |  | e.g. Q1, Q2 — for grouping List view. |
| **Question** | `question_text` | Small Text | v |  |  | List view. |
| **Dimension** | `dimension` | Select | v |  | `Communication`, `Professionalism`, `Value`, `Timeliness`, `Clarity`, `Independence`, `Follow-up`, `Overall Quality` | Communication, Professionalism, Value, Timeliness, Clarity, Independence, Follow-up or Overall Quality. List view. |
| **Rating** | `rating` | Rating | v |  | 5 | 1-5 scale 1 to 5 stars; values of 2 or lower set Escalated on the parent. List view. |
| **Comment** | `comment` | Small Text |  |  |  |  |

- Ratings feed the parent's Average Score, and a rating of 2 or lower escalates the survey.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v | v | v | v | v |
| Quality Reviewer | v | v |  |  | v | v | v |
| Auditor | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Audit Engagement](audit-engagement.md): via `engagement_reference`
- `Department` (stock Frappe/ERPNext DocType): via `auditee_department`
- `User` (stock Frappe/ERPNext DocType): via `reviewed_by`

## Behaviour

- If Anonymous is ticked, Respondent Name is cleared on every save.
- Average Score is the mean of the Rating values in the Responses table, rounded to 2 decimals; rows with a rating of 0 or blank are left out, and the score is 0 when there are no rated rows.
- Escalation: Escalated is ticked automatically when Overall Satisfaction Score is 2 or lower (and not zero), or when any response rating is 2 or lower (and not zero). It is never cleared automatically, so a reviewer unticks it by hand once handled.
- `get_survey_summary(engagement_reference=None)` is a whitelisted function returning the number of surveys, the mean overall score, the mean average score and the number escalated, optionally for one engagement. See the API reference.
- The DocType has no workflow, notification or form script; the Status field (New, Under Review, Responded, Closed) is moved by hand.
- The public web form `stakeholder-survey` creates these records; it does not ask for question-level ratings, so Responses stays empty and Average Score is 0 for web submissions.
- Permissions: Chief Audit Executive, Audit Manager and System Manager (create, write, delete), Quality Reviewer (read and write), Auditor (read, report, print, email). Guests can submit through the web form but cannot read records.

## Related pages

- [Reference index](README.md)
