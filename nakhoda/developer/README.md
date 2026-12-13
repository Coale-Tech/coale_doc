---
title: Developer guide
order: 70
---

This section is for engineers who read, extend or test the Nakhoda code. It describes the code at `HEAD` of `https://github.com/Coale-Tech/nakhoda`. Where the repository's planning documents (`docs/SPEC.md`, `docs/plan/`, the ADRs) disagree with the code, these pages follow the code and say so.

## Pages

| Page | What it covers |
|---|---|
| [Architecture](architecture.md) | The layers, the two request paths, and the two AI stacks. |
| [Operation grammar](operation-grammar.md) | The closed set of eleven operations, the expression language, validation rules and errors. |
| [Permission model implementation](permissions-implementation.md) | How row and table permissions are enforced on each path. |
| [hooks.py walkthrough](hooks.md) | Every hook the app registers and why. |
| [Intelligence templates](intelligence-templates.md) | The template folder format and the `nakhoda_intelligence_templates` hook. |
| [Skills](skills.md) | The `SKILL.md` format and how skills attach to domain agents. |
| [MCP plugin interface](mcp-plugins.md) | How an external MCP server is attached and how its tools are gated. |
| [Adding a connector](adding-a-connector.md) | The connector pattern, and why it is not on the production path. |
| [Adding a domain agent](adding-a-domain-agent.md) | A persona, its skills, and its registration with Flow. |
| [Frontend](frontend.md) | The Vue app's layout, build and tests. |
| [Testing](testing.md) | Test suite layout, commands and CI jobs. |
| [Repository rules](contributing.md) | Clean room, CLA, licence, lint floors. |
