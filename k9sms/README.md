---
title: K9 Management System
order: 10
---

The K9 Management System (app `k9sms`, publisher CoaleTech) is a Frappe application for running a working-dog unit: police, military, security, or search and rescue. It keeps one authoritative record per dog, assigns dogs to handlers and kennels, logs deployments and incidents, tracks veterinary care, training and certification, feeds dogs against ERPNext stock, and gives unit commanders a readiness view. It requires `frappe`, `erpnext` and `hrms` (handlers are HR `Employee` records, departments are ERPNext `Department` records, food and medication are ERPNext `Item` records).

The app ships two user interfaces: the Frappe Desk (workspaces, lists, forms, reports, print formats) and a Vue single-page app at `/k9sms` (see [Frontend access](getting-started/frontend-access.md)).

## Who uses it

| Role | Typical work |
|------|--------------|
| K9 Unit Commander | Approves incident reports, handler assignments and medical leave; reads readiness and compliance reports |
| K9 Handler | Logs deployments, feedings, training sessions and weights; raises incident reports |
| K9 Veterinarian | Medical records, vaccinations, medical leave approval, weight review |
| K9 Training Supervisor | Specializations, certifications, training logs, compliance reports |
| K9 Quartermaster | Diet plans, feeding logs, vehicles, kennel stock |
| K9 Kennel Technician | Feeding logs, weight logs, medical records (draft entry) |
| K9 Legal | Reviews use-of-force and bite incidents, court pack |
| K9 Auditor | Read-only access, including the security audit log |
| K9 System Manager | Configuration and master data |

The full permission matrix is in [Roles and permissions](getting-started/roles-and-permissions.md).

## Module map

The app has five modules, each with its own workspace in the Desk.

| Module (workspace) | DocTypes and reports | Workflow page |
|--------------------|----------------------|---------------|
| K9 Management | K9 Profile, K9 Handler Assignment, K9 Kennel Facility, K9 Breed, K9 Scent Type, K9 Security Audit Log, K9 System Settings, report K9 Unit Readiness | [Profile lifecycle](workflows/k9-profile-lifecycle.md), [Handlers and kennels](workflows/handler-assignment-and-kennels.md), [Security and emergency card](workflows/security-audit-and-emergency-card.md) |
| K9 Operations | K9 Deployment, K9 Incident Report, reports K9 Deployment Statistics, K9 Service Statistics, K9 Court Pack Generator | [Deployments and readiness](workflows/deployments-and-readiness.md), [Incidents and court pack](workflows/incident-reports-and-court-pack.md) |
| K9 Health | K9 Medical Record, K9 Medical Leave, K9 Weight Log, Veterinary Provider, K9 Vaccine Type, report K9 Health Summary | [Health and veterinary records](workflows/health-welfare-and-veterinary-records.md) |
| K9 Training | K9 Specialization, K9 Training Program Template, K9 Training Program, K9 Training Log, K9 Certification, K9 Monthly Training Record, K9 Training Compliance Report, reports for certification status, monthly summary and program progress | [Training and certification](workflows/training-programs-and-certification.md) |
| K9 Logistics | K9 Diet Plan, K9 Feeding Log, K9 Vehicle | [Logistics and feeding](workflows/logistics-and-feeding.md) |

Breeding programmes, CRM and general inventory are not implemented in this app. Retirement is a status on the K9 Profile (see the profile lifecycle page), and stock handling is limited to the Stock Entry created by a Feeding Log and the Material Requests created by the daily stock check.

## Process overview

```mermaid
flowchart LR
    P[K9 Profile] --> A[Handler Assignment]
    A --> D[Deployment]
    D -->|use of force or bite| I[Incident Report]
    I --> C[Court Pack report]
    P --> H[Medical Record / Weight Log]
    H -->|serious leave| L[Medical Leave]
    L -->|status Medical Leave| D
    P --> T[Training Log]
    T --> G[Certification]
    G --> R[Unit Readiness]
    P --> F[Diet Plan]
    F --> E[Feeding Log]
    E --> S[(ERPNext Stock Entry)]
```

## Sections

| Section | What it contains |
|---------|------------------|
| [Getting started](getting-started/README.md) | Installation, system settings, roles and permissions, first-run checklist, frontend access |
| [Workflows](workflows/README.md) | One page per business process, step by step, with screenshots and the validation rules enforced in code |
| [Reference](reference/README.md) | One page per DocType with every field, permissions and controller behaviour |
| [Reports](reports/README.md) | One page per report |
| [Administration](administration/README.md) | Scheduled jobs, notifications, APIs, audit log, troubleshooting |
| [Developer](developer/README.md) | Architecture, hooks, events, extending the app |

## Conventions used in these pages

- Screenshots come from a sandbox site populated with fictional dogs, handlers and kennels; every record name beginning `DOCS` is fictional.
- Where this documentation shows a validation message it is quoted from the application source or reproduced on the sandbox.
- A block starting `> **Unverified:**` marks behaviour that could not be confirmed in code or on screen.
