---
title: Dashboard agents and chat
order: 60
---

Every intelligence dashboard has a chat button. It opens a Flow chat panel wired to an agent that knows that dashboard: it can read the figures you are looking at, look up verified queries and run read-only pipelines. Use it to ask "why did this move" without leaving the page.

## Before you start

| Need | Detail |
|---|---|
| Flow in the browser | The button calls `window.flow.open`. If Flow's chat is not loaded, a toast reads "Flow's chat is not available for your account. If the chat cannot start, ..." |
| A started session | If chat cannot start: "Could not start the chat." |
| An enabled `Flow Model` | The agents are only declared when a model exists |

## Open the chat

1. Open any dashboard under **Intelligence** in the sidebar, or **Overview**.
2. Click the chat button (labelled "Chat · <dashboard>" on a dashboard, "Chat" elsewhere).
3. Type your question. The agent answers in under 150 words unless you ask for more.

The session id is cached in the browser's `localStorage` under `nakhoda:chat:<agent>`, so reopening the panel resumes the conversation.

## The agents

Agents are built in `nakhoda/ai/domains.py` and synced to Flow on `bench migrate`. The Flow agent name is `nakhoda/<Type> Intelligence`. The chat button picks the type from the route (`chatAgent` in `helpers/dashboards.ts`); a route that is not a dashboard uses **General**.

| Dashboard | Agent type |
|---|---|
| Overview | Executive |
| Revenue & Customers | Sales (its skills also cover the customer topics; the `Customer` type exists but this page does not use it) |
| Finance | Financial |
| Tax | Tax |
| Procurement | Procurement |
| Pricing | Pricing |
| Inventory | Inventory |
| Manufacturing | Manufacturing |
| Marketing & CRM | Marketing |
| People | HR |
| Sustainability | ESG |
| Risk | Risk |
| Machine Learning | ML |

The `Dashboard AI Agent Config` DocType also lists `Budget Variance` and `General` as types. Permissions: `System Manager` read, write, create and delete; `Nakhoda Intelligence` and `Insights User` read.

Each agent has up to 12 iterations and four tools:

| Tool | Use |
|---|---|
| `dashboard_snapshot` | Reads the dashboard's page endpoints as you, using the filter you last used, and returns a compact payload within 7,000 characters (9,000 for one section or skill) |
| `find_verified_query` | Looks for a matching verified query |
| `find_tables` | Retrieves relevant documents from the semantic model |
| `run_pipeline` | Runs a read-only pipeline |

`dashboard_snapshot` errors you may see in a reply: "No snapshot for ...", "Skill ... is not configured for ...", "No section ...".

The persona comes from `nakhoda/intelligence/agents/registry.py`. Skills come from `skills/<name>/SKILL.md` in the app and are synced into Flow as `nakhoda/<name>`.

## Administrator guidance

Each agent can carry extra instructions that you write once for everyone.

1. Open **Settings** at the bottom of the sidebar and choose the **Agents** tab.
2. For the agent, set the on/off toggle, choose a model, and note the skills badges.
3. Write the **Guidance** text and click **Save guidance**.

The text is appended to the prompt as "Guidance from your administrator." Saving rebuilds the agent in Flow. A **Not set up** badge appears when the agent has not been synced yet; run `bench migrate`.

Backing records: `Dashboard AI Agent Config` (guidance and toggles). The API is `nakhoda.api.agents`: `list_agents` needs read on `Nakhoda Settings`; `set_model` and `update_agent` need write.

| Error | Fix |
|---|---|
| {0} is not an enabled Flow Model. | Enable the model in Flow |
| No agent for {0}. | The dashboard type has no agent |
| {0} is not set up yet. Add a Flow Model, then run migrate. | Add a model and migrate |

## Verify

- Open the chat on **Finance** and ask "What is liquid cash?" The reply must agree with the **Liquid cash** tile.
- Change the dashboard period and ask again. The agent reads the last filter you used.

> **Unverified:** The older `agent/manager.py` `ask` path (tiers FAST, BALANCED, PREMIUM) is separate from these Flow agents. No screen calls it.
