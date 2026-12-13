---
title: Skills
order: 60
---

A skill is a short playbook a domain agent can load when a question matches it: where a dashboard's figures live in the data it returns, what they mean, and how to read patterns. Skills keep the agent's base prompt small and keep interpretation in versioned text files rather than in prompts that drift.

## Where skills live

`skills/<name>/SKILL.md` at the repository root. There are 80 folders. The folder name, the `name:` in the frontmatter and the Flow skill name (`nakhoda/<name>`) must agree: a test requires the frontmatter `name:` to equal the folder name, because Flow rejects a skill whose name differs from its folder.

## File format

```markdown
---
name: customer-actions
description: "The prioritised customer action queue: ... Use when the question is about the Actions tab: who should we call, next best action, ..."
---
# Actions tab

## Where the data is
...

## What it means
...

## Reading patterns
...

## Drill down
...
```

| Part | Rules |
|---|---|
| Frontmatter `name` | Equal to the folder name. |
| Frontmatter `description` | Quoted. Names the subject and then lists the phrasing that should trigger it, starting with "Use when ...". The agent sees only this line until it loads the skill, so the trigger phrases decide whether it is chosen. |
| `# <Tab>` | One heading naming the dashboard tab. |
| `## Where the data is` | The root key of the payload, then each figure as an `endpoint.top_level_key.path` in backticks, with caps (for example "capped at 100 entries"), the true-count field, and the **empty case**. |
| `## What it means` | The rules behind the numbers: thresholds, bands, which amounts include what. State what a field does **not** mean. |
| `## Reading patterns` | Combinations of figures and what to conclude or do. |
| `## Drill down` | Optional. The DocTypes and fields to use with `run_pipeline` when the snapshot does not hold the answer. |

Write only what the code computes. A skill that names a field the endpoint does not return makes the agent quote nothing, or invent.

## How skills reach an agent

`ai/domains.py` has a `SKILLS` dict from dashboard type to a list of skill names. Types: Sales, Customer, Financial, Executive, Pricing, ML, Inventory, Procurement, Risk, HR, Manufacturing, Marketing, ESG, Tax. `build()` passes `skills=SKILLS.get(type, [])` to the Flow `Agent`. A test requires that **every** `skills/<name>/SKILL.md` is attached to some agent, so an orphan skill fails the build.

The agent calls the tool `dashboard_snapshot(dashboard, section, skill)`. With a `skill` argument, it returns the playbook text **and** the figures the playbook refers to in one call, so the model reads the rule and the data together. `analyst.SNAPSHOTS` maps each dashboard to the `(module, function)` pages that produce its figures; every endpoint named there must exist under `nakhoda/api/intelligence`, and a test checks it.

The snapshot runs as the signed-in user through the same permission checks as the dashboard (see [Permission model implementation](permissions-implementation.md)).

> **Unverified:** how the `skills/` folder is registered in Flow. `hooks.py` has no skills hook and the comment in `domains.py` says the playbooks are "kept in Flow as `nakhoda/<name>`". Flow probably discovers `skills/` in installed apps, but that code lives in Frappe Flow and was not read.

## Adding a skill

1. Create `skills/<name>/SKILL.md` with `name:` equal to the folder name.
2. Add `<name>` to the right dashboard type in `SKILLS` in `nakhoda/ai/domains.py`.
3. Check every path you cite exists in the endpoint's real payload.
4. Run `nakhoda.tests.test_domain_agents`.
