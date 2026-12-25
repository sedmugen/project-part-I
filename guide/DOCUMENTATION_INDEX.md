# DailyKhata: Documentation Index

| Field | Details |
| :--- | :--- |
| **Version** | 1.0 (Final) |
| **Date** | 23 December 2026 |
| **Team size** | 4 BS Computer Science students |
| **Total documents** | 20 (16 Must Have, 3 Good to Have, 1 Only If Needed) |

This file lists the documents to write for DailyKhata and the order to write them in.

## Rules for Writing Every Document

1. `APP_OVERVIEW.md` is the only source of truth for what the product is and does. If a document disagrees with it, fix the document.
2. To change a feature or rule, update `APP_OVERVIEW.md` first, then the other documents, and record the change in `docs/DECISIONS_LOG.md`.
3. Do not add features that are not in `APP_OVERVIEW.md`. If something is missing, ask the team.
4. Follow `DOCUMENTATION_STANDARD.md`.
5. Do not describe anything as built or tested until it is.
6. Give each requirement one code in the SRS. Other documents use the same code.
7. Write each fact in one main document. Other documents link to it.

## Priority Guide

- **Must Have:** needed for SRS or SDS grading, or to build a safe, working app.
- **Good to Have:** short guides that help with teamwork, deployment and use.
- **Only If Needed:** write only if the team builds optional features.

---

## 1. Start Here

| Document | File | Priority | What it covers |
| :--- | :--- | :--- | :--- |
| App Overview | `APP_OVERVIEW.md` | Must Have | What DailyKhata does, who uses it, features, Admin role, privacy rules and build order |
| Documentation Standard | `DOCUMENTATION_STANDARD.md` | Must Have | Writing, evidence, requirement code, format and checking rules |

## 2. Requirements (SRS Package)

| Document | File | Priority | What it covers |
| :--- | :--- | :--- | :--- |
| Software Requirements Specification | `docs/SRS.md` | Must Have | Target market, problem, stakeholders, research, business, functional and non-functional requirements, choice of software model |
| Use Cases and User Stories | `docs/USE_CASES_AND_USER_STORIES.md` | Must Have | Use case list, use case diagrams and user stories for Users and Admins |
| Data and Dataset Requirements | `docs/DATA_AND_DATASETS.md` | Must Have | Data fields, 20-receipt test set, analytics data and made-up data for Admin testing |
| Traceability Matrix and Validation | `docs/TRACEABILITY_MATRIX.md` | Must Have | Links each requirement to use cases, design parts and tests |

## 3. Design (SDS Package)

| Document | File | Priority | What it covers |
| :--- | :--- | :--- | :--- |
| Design Specification and Architecture | `docs/SDS_ARCHITECTURE.md` | Must Have | Reasons for the software model, system architecture, component and deployment diagrams, design choices |
| Database Design and ERD | `docs/DATABASE_DESIGN.md` | Must Have | Entity Relationship Diagram, tables, default Chart of Accounts, store and product lists, anonymous summary tables |
| System Diagrams | `docs/SYSTEM_DIAGRAMS.md` | Must Have | Class diagram or Data Flow Diagram, sequence diagrams, activity and state diagrams |
| Screens and Navigation | `docs/UI_UX_DESIGN.md` | Must Have | Wireframes, final screens, navigation flow and Admin Dashboard layout |
| Core Logic Guide | `docs/CORE_LOGIC_DESIGN.md` | Must Have | Step-by-step rules for bookkeeping, product prices, budgets, upcoming bills, Money Assistant and Admin analytics |

## 4. API, Security and Privacy

| Document | File | Priority | What it covers |
| :--- | :--- | :--- | :--- |
| API and Outside Services | `docs/API_AND_INTEGRATIONS.md` | Must Have | User and Admin API endpoints, OCR, voice-to-text and AI connections |
| Security and Privacy Plan | `docs/SECURITY_AND_PRIVACY.md` | Must Have | Login rules, consent, safe uploads, deletion, Admin access wall, minimum group size, privacy notice |

## 5. Testing, Setup and Running

| Document | File | Priority | What it covers |
| :--- | :--- | :--- | :--- |
| Testing and Quality Plan | `docs/TESTING_PLAN.md` | Must Have | Acceptance tests, OCR accuracy, AI accuracy, privacy tests for Users and Admins, 5-user trial |
| Setup and Coding Guide | `docs/SETUP_AND_CODING_GUIDE.md` | Must Have | How to install and run the project, code rules, Git branch and review steps |
| Deployment and Backup Guide | `docs/DEPLOYMENT_AND_OPS.md` | Good to Have | Building the Android app, deploying the server and Admin website, backups, common problems |

## 6. Decisions, User Help and AI Context

| Document | File | Priority | What it covers |
| :--- | :--- | :--- | :--- |
| Decisions and Change Log | `docs/DECISIONS_LOG.md` | Must Have | Major scope, technology and architecture choices |
| AI Context and Review Rules | `docs/AI_CONTEXT.md` | Good to Have | Short project guide and consistency checklist for AI tools such as Claude |
| User Guide and FAQ | `docs/USER_GUIDE.md` | Good to Have | How to use the app and common questions |
| Optional Features | `docs/OPTIONAL_FEATURES.md` | Only If Needed | Short specifications for any optional features the team builds |

---

## Writing Order

| Step | Write | Why at this point |
| :--- | :--- | :--- |
| 1 | `AI_CONTEXT.md` (if used), `DECISIONS_LOG.md` | Sets the rules and starts the record |
| 2 | `SRS.md` | All later documents use its requirement codes |
| 3 | `USE_CASES_AND_USER_STORIES.md`, `DATA_AND_DATASETS.md` | Expands the requirements |
| 4 | `SDS_ARCHITECTURE.md`, `DATABASE_DESIGN.md`, `SECURITY_AND_PRIVACY.md` | Privacy must shape the design from the start |
| 5 | `CORE_LOGIC_DESIGN.md`, `SYSTEM_DIAGRAMS.md`, `UI_UX_DESIGN.md`, `API_AND_INTEGRATIONS.md` | Detailed design |
| 6 | `TESTING_PLAN.md`, `TRACEABILITY_MATRIX.md` | Checks that every requirement is covered |
| 7 | `SETUP_AND_CODING_GUIDE.md` | Written when coding starts, after technology is chosen |
| 8 | `DEPLOYMENT_AND_OPS.md`, `USER_GUIDE.md` | Written when the app can run |

Start the traceability matrix in Step 2 and keep adding to it.

---

## Marking Sheet Coverage

| Marking sheet | Where it is covered |
| :--- | :--- |
| SRS (16 activities) | `SRS.md`, `USE_CASES_AND_USER_STORIES.md`, `DATA_AND_DATASETS.md`, `UI_UX_DESIGN.md`, `TRACEABILITY_MATRIX.md`, `TESTING_PLAN.md` |
| SDS (10 activities) | `SDS_ARCHITECTURE.md`, `DATABASE_DESIGN.md`, `SYSTEM_DIAGRAMS.md`, `UI_UX_DESIGN.md`, `TRACEABILITY_MATRIX.md` |

Before submitting, check each activity on the official marking sheet against these files.

`APP_OVERVIEW.md`, `DOCUMENTATION_STANDARD.md` and this index are in the root folder. All other files are in `docs/`.
