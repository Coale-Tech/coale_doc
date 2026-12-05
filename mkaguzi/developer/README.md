---
title: Developer
order: 70
---

This section is for developers who read, integrate with or extend the `mkaguzi` app. It describes how the app is built, every hook it registers, the whitelisted API methods, and recipes for common extensions. The app is a Frappe app that requires ERPNext. Customer-facing behaviour is described in [Workflows](../workflows/README.md) and [Administration](../administration/README.md); the field-level description of each DocType is in the reference pages.

| Page | What it covers |
|------|----------------|
| [Architecture](architecture.md) | Modules, packages, how DocTypes, agents, the audit trail and the scheduler fit together |
| [Hooks and events](hooks-and-events.md) | Every entry in `hooks.py`, what each handler does, and what runs on install and migrate |
| [API reference](api-reference.md) | Whitelisted methods under `mkaguzi.api`, their arguments, permissions and results |
| [Extending Mkaguzi](extending-mkaguzi.md) | Recipes: audit another DocType, add a monitoring rule, add an agent type, add a report, change notifications, seed data |

Work on a development bench only. Do not run migrations or code against a production site to test an extension.
