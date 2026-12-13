---
title: Adding a domain agent
order: 90
---

A domain agent is a Frappe Flow agent that answers questions about one dashboard: Sales, Financial, Inventory and so on. Nakhoda builds one agent per registered dashboard type from a **persona** (the dashboard's system prompt and routing keywords) plus a fixed set of read-only tools and a list of skills. This page shows what to add for a new type.

Registered types today (`AgentRegistry`): Customer, ESG, Executive, Financial, General, HR, Inventory, Manufacturing, Marketing, Pricing, ML, Procurement, Risk, Sales, Tax.

## How agents are built

`nakhoda/ai/domains.py`:

- `types()` imports every module in `nakhoda/intelligence/agents/` (so each module's `@AgentRegistry.register(...)` runs) and returns the registered dashboard types in name order.
- `build(dashboard_type, model)` makes a `frappe.flow.Agent` with:
  - `name`: `nakhoda/<Type> Intelligence` (`SUFFIX = "Intelligence"`).
  - `description`: the persona's `description`.
  - `instructions`: the persona's default system prompt with its "Current Dashboard Data" block removed, then the shared `TOOLS` text (the grammar and the instruction to call `dashboard_snapshot`), then, if set, the text of **Dashboard AI Agent Config** `guidance` for the type under the heading `## Guidance from your administrator`.
  - `tools`: `analyst.dashboard_snapshot`, `analyst.find_verified_query`, `analyst.find_tables`, `analyst.run_pipeline`.
  - `skills`: `SKILLS.get(dashboard_type, [])`.
  - `max_iterations`: 12.
- `agents()` returns one agent per type, using `default_model()` (the first enabled **Flow Model**), or `[]` when there is none. The `flow_agents` hook calls it (see [hooks.py walkthrough](hooks.md)).

Domain agents have no tool that needs confirmation: they are read-only, and all four tools run as the signed-in user.

## Steps

1. **Write the persona.** Add `nakhoda/intelligence/agents/<name>_agent.py` with a class that extends `BaseIntelligenceAgent` and is decorated `@AgentRegistry.register("<Type>")`. Set `dashboard_type`, `agent_name` and `description`, and implement the three abstract methods:

   | Method | Returns |
   |---|---|
   | `_get_default_system_prompt(context=None)` | The persona's system prompt. |
   | `_get_default_quick_actions()` | A list of dicts for the chat's quick actions. |
   | `_get_default_routing_keywords()` | A list of words that identify a question for this dashboard. |

   An administrator can override quick actions, keywords and guidance in **Dashboard AI Agent Config**; the defaults apply when that record is absent.

2. **Make the data reachable.** Add an entry for the type in `analyst.SNAPSHOTS`: the `(module, function)` pages under `nakhoda/api/intelligence` that produce its figures. Every function named must exist; `tests/test_domain_agents.py` asserts that each dashboard that has skills is in `SNAPSHOTS` and that each snapshot function resolves.

3. **Declare the dashboard's DocTypes.** Add the type and its DocTypes to `DASHBOARD_DOCTYPES` in `nakhoda/intelligence/permissions.py`, so `authorize_dashboard` can refuse a user who cannot read them (see [Permission model implementation](permissions-implementation.md#dashboard-authorisation)). A type missing from the dictionary raises `Unknown dashboard type`.

4. **Add skills.** Create `skills/<name>/SKILL.md` playbooks and list them under the type in `SKILLS` (see [Skills](skills.md)).

5. **Migrate.** Run `bench --site <site> migrate`. Flow reads the `flow_agents` hook and registers `nakhoda/<Type> Intelligence`.

6. **Test.** Run `python -m unittest nakhoda.tests.test_domain_agents`. It needs no site.

## What not to do

- **Do not give a domain agent a write tool.** The `Executive Reporter` is the one agent with a tool that has side effects (`send_executive_report`, `requires_confirmation=True`), and it is built separately in `ai/executive.py`.
- **Do not widen permissions in the persona.** The persona text is not a security boundary. Permission is enforced by the tools and the data layer.
- **Do not hard-code figures in the prompt.** The persona's data block is deliberately stripped; the agent gets figures from `dashboard_snapshot`.

> **Unverified:** the full set of roles Flow requires to run a domain agent. Ask needs `Flow User` (checked in `ai/ask.py`); no equivalent check was found for the domain agents, so Flow's own rules apply.
