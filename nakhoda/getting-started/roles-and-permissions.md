---
title: Roles and permissions
order: 60
---

Nakhoda's access rules come from three places: the permission rows on its DocTypes, a few role checks in its endpoints, and the way every question is run as the person asking. This page lists the roles, gives the permission matrix for every DocType, lists the actions that need a specific role, and explains how Nakhoda keeps a question from returning data you may not see.

## Roles

Nakhoda does not ship a role fixture. Frappe creates a Role record for each role named in a DocType's permission rows when the DocType is synced, so the roles below exist after [installation](installation.md) and nobody holds them until you assign them.

| Role | Source | Typical holder |
|---|---|---|
| System Manager | Frappe | Installs and configures everything. Has full rights on every Nakhoda DocType. |
| Nakhoda Admin | Nakhoda | Runs the app: settings, semantic model, templates, verified queries, MCP servers, notebooks. Full rights on the native Nakhoda DocTypes. |
| Nakhoda User | Nakhoda | Day-to-day users of the native records: their own agent runs and thread turns, verified queries, read access to metrics, spaces, templates and the semantic model. |
| Nakhoda Intelligence | Nakhoda | Uses the dashboard AI chat and the intelligence records that came from the fork. |
| Flow User | Frappe Flow | Required to use **Ask**. Nakhoda does not create or grant it. |
| Insights Admin, Insights User, Insights Viewer | Stock Insights and the fork | Hold rights on the records that came from the fork. Insights User mirrors Nakhoda Intelligence; Insights Viewer and Insights Admin have a few rows each (see the matrix). |
| HR Manager, HR User | ERPNext HRMS | Needed, in addition to read access, to open the HR dashboard. |

`Nakhoda Analyst` is the name of the Flow Agent that answers questions. It is not a role.

> **Note:** The repository's design record (ADR 0002) says the `Nakhoda Intelligence` role is not granted to anyone by default, and that every Ask user needs `Flow User`. Assign the roles you need after installing.

## Permission matrix

Each cell shows what the role can do at permission level 0:

| Letter | Meaning |
|---|---|
| R | Read |
| W | Write |
| C | Create |
| D | Delete |
| S | Submit |
| X | Cancel |
| `*` | Only for documents the person owns |
| `-` | The role has no rows on this DocType |

Share, export, report, email and print are also granted on many of these rows. They are not shown here; open the DocType's role permissions in the Desk for the complete picture. Child tables have no permissions of their own. They follow their parent: AI Knowledge Document, Insights Territory Geo Map, Nakhoda Intelligence Metric, Nakhoda Intelligence ML Operation and Nakhoda Semantic Field.

### Native Nakhoda DocTypes

| DocType | System Manager | Nakhoda Admin | Nakhoda User |
|---|---|---|---|
| Nakhoda Agent Run | RWCD | RWCD | RC* |
| Nakhoda Dashboard Version | RWCD | RWCD | R |
| Nakhoda Intelligence Settings (single) | RW | RW | - |
| Nakhoda Intelligence Template | RWCD | RWCD | R |
| Nakhoda MCP Server | RWCD | RWCD | - |
| Nakhoda Metric | RWCD | RWCD | R |
| Nakhoda Notebook Run | RWCD | RWCD | - |
| Nakhoda Semantic Model | RWCD | RWCD | R |
| Nakhoda Settings (single) | RW | RW | - |
| Nakhoda Space | RWCD | RWCD | R |
| Nakhoda Thread Turn | RWCD | RWCD | RC* |
| Nakhoda Verified Query (submittable) | RWCDSX | RWCDSX | RWC |

A Nakhoda User can create a Verified Query but cannot submit it. Only a submitted verified query is matched by Ask, so submitting is an approval step that stays with System Manager and Nakhoda Admin.

### Records moved in from the Coale Insights fork

| DocType | System Manager | Nakhoda Intelligence | Insights User | Insights Viewer | Insights Admin |
|---|---|---|---|---|---|
| AI Insight Alert | RWCD | R | R | - | - |
| AI Insight Feedback | RWCD | RC | RC | - | - |
| AI Insight Share | RWCD | RC | RC | - | - |
| AI Knowledge Base | RWCD | R | R | - | - |
| AI Usage Log | RWCD | R | R | - | - |
| Dashboard AI Agent Config | RWCD | R | R | - | - |
| Dashboard Chat Session | RWCD | RWCD | RWCD | RWC | - |
| Executive Report | RWCD | R* | R* | - | - |
| Insights AI Query | RWCD | RWC | RWC | RC | - |
| Insights Financial Action | RWCD | RWC | RWC | - | RWCD |
| Insights Notebook | RWCD | RWCD | RWCD | - | - |
| Search Activity Log | RWCD | R | R | - | - |
| Search Favorite | RWCD | RCD* | RCD* | - | - |

## Actions that need a role

Some actions are gated in code, on top of the DocType rows.

| Action | Requirement |
|---|---|
| Ask a question | The **Flow User** role. |
| Run a verified query | Read access to the underlying data; the query runs as you. |
| Save or regenerate a Semantic Model record (**Regenerate**, row editor **Save**) | Nakhoda Admin or System Manager. |
| View the semantic coverage tiles and list | Read permission on Nakhoda Semantic Model. |
| Edit Nakhoda Settings in the dialog | Write permission on Nakhoda Settings (Nakhoda Admin or System Manager). |
| Edit the finance parameters and the query engine in the dialog | Write permission on Nakhoda Intelligence Settings. |
| Import, update or revert an intelligence template, or patch a dashboard | Nakhoda Admin or System Manager. |
| Run notebook cells | Nakhoda Admin or System Manager. |
| Test a Nakhoda MCP Server | System Manager or Nakhoda Admin, and write permission on the record. |
| View AI provider status or test a provider connection | System Manager, plus read or write on Nakhoda Intelligence Settings. |
| Use the dashboard AI chat | The **Nakhoda Intelligence** role, plus the permission the endpoint asks for on the chat records, plus read on every DocType the dashboard is built from. |
| Open the HR dashboard | Read on the HR DocTypes the dashboard uses, and the **HR Manager** or **HR User** role. |

The web app marks a user as an administrator when they hold Nakhoda Admin or System Manager. That flag comes from the page's boot data. The server checks above are the ones that count.

## How a question is restricted

Nakhoda never runs a question with more rights than the person asking. The rule is structural: there is no setting that turns user permissions off.

### Ask

1. The agent proposes a pipeline from the closed operation list. A pipeline outside the list is refused with the error title **Invalid pipeline**.
2. Nakhoda translates the SQL part of the pipeline into a stock Insights query on the **Site DB** data source.
3. Stock Insights builds and runs that query as the signed-in user, inside that user's permission context. Nakhoda refuses to run it for anyone else: the bridge raises `The bridge runs only as the signed-in user.` if the user differs from the session user.
4. If the pipeline ends in a machine-learning operation (`forecast`, `detect_anomalies`, `segment` or `score`), that step runs afterwards on the rows that came back, capped at the row limit.

What you see:

| Case | Result |
|---|---|
| You may not read a table, or a column at a higher permission level | A permission error from Insights. It is never an empty result, so a count cannot read as a false zero. |
| A role you hold limits you to your own documents (`if_owner`) or has a permission-query hook | The answer carries a notice that your permissions may have narrowed it. The notice says "may" and gives no count. |
| The result is larger than **Max Rows Returned** | It is cut at that limit and flagged as truncated. |

Evidence in a written report is stored as a reference to the agent run, so the numbers re-run under the reader's permissions rather than the author's.

The agent's instructions also tell it to say it cannot see a table when you lack permission, instead of guessing.

> **Unverified:** The narrowing notice looks at a role's `if_owner` flag and at `permission_query_conditions` hooks. It does not consult Server Script permission queries, so a Server Script that narrows rows does not trigger the notice. The rows are still filtered.

> **Unverified:** The repository also contains an older permission layer, `nakhoda/engine/permissions.py`, written for the ibis engine. It applies Frappe's own row conditions and permitted fields, answers a child table through its parent, and treats anything it cannot model as the empty table. This page could not confirm that the Ask path still uses it; at HEAD Ask goes through the Insights bridge described above.

### Intelligence dashboards

The dashboards read your data through `nakhoda/intelligence/permissions.py`. It is on for every user and fails towards showing less.

| Rule | Effect |
|---|---|
| Read check per DocType | A DocType you cannot read returns zero rows. |
| Row filter | Frappe's own permission query for you (user permissions, owner rules, company restrictions) is applied as a subquery on every table. The filter is skipped only when the query provably restricts nothing; one that cannot be parsed is enforced. |
| Column filter | Only fields you may read are returned, honoring permission levels. Virtual fields are dropped. |
| Child tables | A child table answers to its parents: you see its rows only through parents you can read. With no readable parent, you see nothing. |
| Whole-dashboard check | A dashboard opens only if you can read every DocType it is built from. If one is missing, the error names it. This costs access to people who used to see partial figures, by design: a total missing a half of its inputs is wrong in a way the screen cannot show. |
| Companies | A report is limited to the companies you may read. Asking for another company raises a permission error. |
| HR | The HR dashboard also needs the HR Manager or HR User role, because plain read on Employee and Salary Slip is held by every employee through self-service. |
| DuckDB | On the DuckDB engine, the permission SQL is translated from MySQL to DuckDB and applied the same way. |

The Administrator is not special-cased. Frappe emits an unfiltered permission query for users who may read everything, and that is what the filter applies.

## Grant access

1. Create the person as a User in the Desk.
2. Add **Flow User** so they can use Ask. Add **Nakhoda User** for ordinary use of Nakhoda's records, or **Nakhoda Admin** for administrators.
3. Add **Nakhoda Intelligence** if they should use the dashboard AI chat and the fork's intelligence records.
4. Give the person the ERPNext roles that read the data they will ask about. Nakhoda adds no data access of its own: a Sales User sees sales data in Ask only if the Sales User role can read it.

## Related pages

- [Nakhoda Settings](settings.md)
- [First run](first-run.md)
- [Reference](../reference/README.md)
