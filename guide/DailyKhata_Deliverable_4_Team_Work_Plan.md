---
title: "DailyKhata Deliverable 4: Team Work Plan"
project: DailyKhata
authors: [Khadijah Zahoor, Aleeza Qaiser, Saad Mughal, Zainab Ali Baig]
supervisor: Nouman Ali
due_date: 2026-12-27
marks: 45
---

# DailyKhata Deliverable 4: Team Work Plan

- **Team:** Khadijah Zahoor, Aleeza Qaiser, Saad Mughal, Zainab Ali Baig
- **Supervisor:** Nouman Ali
- **Deadline:** Submit on Sunday 27 December 2026, before Monday
- **Marks:** 45

## Contents

- [1. Rules that prevent contradictions](#1-rules-that-prevent-contradictions)
- [2. Who owns what](#2-who-owns-what)
- [3. Phases in order](#3-phases-in-order)
- [4. Phase 0: setup (all four)](#4-phase-0-setup-all-four)
- [5. Phase 1: requirement codes (Aleeza)](#5-phase-1-requirement-codes-aleeza)
- [6. Phase 2: use cases (Khadijah)](#6-phase-2-use-cases-khadijah)
- [7. Phase 3: stories and software model (Aleeza)](#7-phase-3-stories-and-software-model-aleeza)
- [8. Phase 4: data (Saad)](#8-phase-4-data-saad)
- [9. Phase 5: prototype](#9-phase-5-prototype)
- [10. Phases 6 and 7: merge and review](#10-phases-6-and-7-merge-and-review)
- [11. Hand-off rules](#11-hand-off-rules)
- [12. Traceability](#12-traceability)

## 1. Rules that prevent contradictions

- APP_OVERVIEW.md decides what the product does. DOCUMENTATION_STANDARD.md decides how we write. DOCUMENTATION_INDEX.md decides where content goes.
- Do not add features, limits or numbers. Leave optional features (Urdu, exports for Users, photo archive and the rest of Section 17) out of this deliverable.
- If something is missing or unclear, write TO BE DECIDED: question, and tell the group.
- A technical choice the overview leaves open is labelled Proposed until the team approves it, then recorded in docs/DECISIONS_LOG.md.
- Nothing is built yet. Do not write that anything works or has been tested.
- Use simple British English and no em dashes. Use the fixed terms: User, Admin, Admin Dashboard, Personal Money Assistant, Product Ledger, upcoming bill, available to spend, draft.
- The example people in the overview are personas, not research participants. Do not add quotes or percentages from the research.
- The Admin role is agreed scope. It must appear in all four work sections.

## 2. Who owns what

| Member | Owns | Files | Rubric marks |
| --- | --- | --- | --- |
| Khadijah | Use cases and use case diagrams | docs/USE_CASES_AND_USER_STORIES.md | 15 |
| Aleeza | Requirement codes, user stories, software model | docs/SRS.md and docs/USE_CASES_AND_USER_STORIES.md | 13 |
| Saad | Data requirements, Admin wireframes, final merge | docs/DATA_AND_DATASETS.md and docs/UI_UX_DESIGN.md | 8 |
| Zainab | User app wireframes and prototype | docs/UI_UX_DESIGN.md | 9 |

## 3. Phases in order

| Phase | Who | Time | Needs | Hands to |
| --- | --- | --- | --- | --- |
| 0. Setup | All four | Fri 25, by 5 pm | The three base files | Aleeza |
| 1. Requirement codes | Aleeza | Fri 25, 5 pm to 9 pm | Overview and D3 work | Khadijah |
| 2. Use cases | Khadijah | Fri 25, 9 pm to Sat 26, 1 pm | Requirement codes | Aleeza |
| 3. Stories and software model | Aleeza | Sat 26, 1 pm to 8 pm | Use cases | Saad |
| 4. Data | Saad | Sat 26, 8 pm to Sun 27, 10 am | Use cases and stories | Zainab |
| 5. Prototype | Zainab (User app), Saad (Admin) | Sun 27, 10 am to 6 pm | Stories and data fields | Saad |
| 6. Merge | Saad | Sun 27, 6 pm to 8 pm | All sections | All four |
| 7. Review and submit | All four | Sun 27, 8 pm to 11 pm | Merged document | Submission |

Saad can start drafting data tables and Zainab rough wireframes on Saturday from Sections 7, 13 and 15 of the overview. They finalise them only after the handoff before their phase.

## 4. Phase 0: setup (all four)

- [ ] Read APP_OVERVIEW.md, the standard and the index
- [ ] Create the shared Git repository or folder, with the three base files in the root and a docs folder
- [ ] Create one Figma file
- [ ] Check the choices in Section 21 of the overview and record any change there first
- [ ] Approve or change the use case list in Phase 2
- [ ] Ask whether D3 requirements already have codes. If they do, keep a table mapping old codes to new ones
- [ ] Approve screen codes SC-001 onwards (the standard does not define them, so record this in DECISIONS_LOG.md)

## 5. Phase 1: requirement codes (Aleeza)

- [ ] List each functional requirement as FR-AREA-001, using the areas in Section 6.2 of the standard: AUTH, ENTRY, OCR, CAT, COA, LEDGER, PRICE, BUD, BILL, AI, ADMIN, ANLY, PRIV
- [ ] List non-functional requirements as NFR-SEC, PERF, USAB, COMP and REL, using the targets in Section 16
- [ ] Give each a shall statement, priority, overview section and acceptance criteria with error cases
- [ ] Never reuse or renumber a code

**Done when:** every required feature in the overview has a testable code. Send the list to Khadijah.

## 6. Phase 2: use cases (Khadijah)

Actors: User and Admin. External actors: OCR service, voice-to-text service, AI service and email service (Proposed).

| Use case | Name | Diagram |
| --- | --- | --- |
| UC-001 | Register with consent | Account |
| UC-002 | Log in and log out | Account |
| UC-003 | Manage account | Account |
| UC-004 | Delete account | Account |
| UC-005 | Add expense manually | Expense entry |
| UC-006 | Add by quick text | Expense entry |
| UC-007 | Add by voice | Expense entry |
| UC-008 | Scan receipt | Expense entry |
| UC-009 | Review and save draft | Expense entry |
| UC-010 | View home, history and search | Tracking and help |
| UC-011 | Edit or delete expense | Tracking and help |
| UC-012 | View Product Ledger | Tracking and help |
| UC-013 | Manage budgets | Tracking and help |
| UC-014 | Manage upcoming bills | Tracking and help |
| UC-015 | Mark bill as paid | Tracking and help |
| UC-016 | Ask Personal Money Assistant | Tracking and help |
| UC-017 | Log in as Admin | Admin |
| UC-018 | View group statistics and platform health | Admin |
| UC-019 | Build Custom Explorer report | Admin |
| UC-020 | Export report | Admin |
| UC-021 | Manage shared lists | Admin |
| UC-022 | Manage account status | Admin |
| UC-023 | View activity log | Admin |

- [ ] For each: ID, title, linked FR codes, primary and secondary actor, trigger, pre-conditions, main success scenario, alternative flows and post-conditions
- [ ] UC-005 to UC-008 and UC-015 all include UC-009, because nothing is saved before the User taps Save
- [ ] UC-020 extends UC-019
- [ ] Draw UML diagrams in PlantUML with a titled system boundary, actors outside, and a short explanation
- [ ] Cover error cases: scan fails or passes 60 seconds, future date, zero amount, possible duplicate, login slowed after 5 wrong tries, result hidden for privacy

**Done when:** every FR code maps to a use case and names match in text and diagrams. Send to Aleeza.

## 7. Phase 3: stories and software model (Aleeza)

- [ ] Write at least one story per use case as US-001: As a User or Admin, I want to..., so that...
- [ ] Link each story to UC and FR codes
- [ ] Priority: Must Have for every required feature. The Admin CSV and PDF export is Must Have
- [ ] Give testable acceptance criteria with the overview’s numbers, for example budget warnings at 80% and 100%, images up to 10 MB, group statistics only with at least 10 users and 20 purchases
- [ ] Choose a software model and get team approval. Incremental is a candidate (Proposed) because Section 20 already has a six-step build order
- [ ] Justify it by requirement stability, two semesters, four students, risk (Version 1 is large), supervisor feedback and technical complexity
- [ ] Map the six build steps to increments
- [ ] Put the choice in SRS.md and record it in DECISIONS_LOG.md. SDS_ARCHITECTURE.md explains it later

**Done when:** all 23 use cases have stories and the model is approved. Send to Saad.

## 8. Phase 4: data (Saad)

- [ ] Make a data dictionary for every group in Section 15: field, type, validation rule and source
- [ ] List all 15 receipt item details from Section 7.2 with exact names
- [ ] Describe relationships in text and a table. The full ERD belongs in DATABASE_DESIGN.md later
- [ ] State rules: amount above zero with 2 decimals, no future date, totals equal the final bill, equal debits and credits
- [ ] State retention: live data and photos erased within 24 hours, backups expire within 30 days, deleted data leaves statistics within 24 hours, chat kept until deleted
- [ ] Keep personal tables separate from anonymous statistics, and apply Section 14
- [ ] Describe the 20 clear English printed receipts test set and its targets (85% final totals, 70% item lines). Mark source, licence and preparation TO BE DECIDED
- [ ] Describe made-up Admin test data for areas such as DHA, Bahria Town and Johar Town, labelled Synthetic Demo Mode
- [ ] State that the team does not train its own OCR or AI models
- [ ] Mark storage volume TO BE DECIDED. The test load of 10 accounts with 1,000 expenses each is a target, not an estimate

**Done when:** every field used in a story exists in the dictionary. Send to Zainab.

## 9. Phase 5: prototype

### Zainab: User app (Android, 360px wide)

| Code | Screen |
| --- | --- |
| SC-001 | Register, privacy policy, group statistics notice and I agree |
| SC-002 | Email verification, log in, password reset |
| SC-003 | Home |
| SC-004 | Manual, quick text and voice entry |
| SC-005 | Receipt capture and loading |
| SC-006 | Draft review |
| SC-007 | History, search, edit and delete |
| SC-008 | Product Ledger |
| SC-009 | Budgets and available to spend |
| SC-010 | Upcoming bills and Mark as paid |
| SC-011 | Personal Money Assistant |
| SC-012 | Account and account deletion |

- [ ] Show states: empty history, field errors, scan failed with retry, duplicate warning, Over by Rs., bad internet
- [ ] Check 150% text size with no sideways scrolling

### Saad: Admin Dashboard (desktop)

| Code | Screen |
| --- | --- |
| SC-013 | Admin log in with two-step login |
| SC-014 | Overview, Geography, Products and Brands, Stores |
| SC-015 | Timing, Spending and Prices, Behaviour and Baskets, Platform Quality |
| SC-016 | Custom Explorer and export |
| SC-017 | Catalogues, Account Status, Audit Log |

- [ ] Every chart shows a summary, filters and period, data coverage, and a note when hidden for privacy (never 0)
- [ ] No screen shows one person’s expenses

**Done when:** main flows can be clicked through, and each screen lists its US codes. Send to Saad for merging.

## 10. Phases 6 and 7: merge and review

- [ ] Write in Markdown first. Each document starts with version, date, status and authors
- [ ] Include all six D4 parts, following the official marking sheet
- [ ] Convert to Word or PDF after team approval: A4, Times New Roman 12 pt and the rest of Section 8 of the standard, or university rules if different
- [ ] Aleeza checks data, Khadijah checks prototype, Saad checks stories, Zainab checks use cases
- [ ] Search for em dashes, repeated codes and names that differ
- [ ] List every TO BE DECIDED item for the team and supervisor
- [ ] Team members verify the diagrams, software model reasons, data checks and prototype themselves, as the AI policy requires

## 11. Hand-off rules

- Hand off only when the Done when line is met and the next person confirms they can use the file.
- Send mistakes back to the owner. Do not rename another member’s codes or terms.
- Product changes go into APP_OVERVIEW.md first, then DECISIONS_LOG.md, then other files.
- Warn the group at once if a handoff will be late.

## 12. Traceability

Keep this in docs/TRACEABILITY_MATRIX.md. Each owner adds their column before handing off.

| Requirement | Use case | User story | Data | Screen |
| --- | --- | --- | --- | --- |
| FR-ENTRY-001 |  |  |  |  |
| FR-OCR-001 |  |  |  |  |
