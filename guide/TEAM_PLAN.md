# DailyKhata Deliverable 4: Team Work Plan

| Field | Details |
| :--- | :--- |
| **Version** | 2.0 |
| **Date** | 25 December 2026 |
| **Status** | Draft |
| **Authors** | Khadijah Zahoor, Aleeza Qaiser, Saad Mughal, Zainab Ali Baig |
| **Supervisor** | Nouman Ali |
| **Deadline** | Sunday 27 December 2026 (before Monday) |
| **Total Marks** | 45 |

## Contents

- [1. Current Repository Documents (Only Sources to Use)](#1-current-repository-documents-only-sources-to-use)
- [2. Rules That Prevent Contradictions (Non-Negotiable)](#2-rules-that-prevent-contradictions-non-negotiable)
- [3. What Deliverable 4 Covers and Who Owns What (45 Marks)](#3-what-deliverable-4-covers-and-who-owns-what-45-marks)
- [4. How Independent Parallel Work Works (No Waiting on Teammates)](#4-how-independent-parallel-work-works-no-waiting-on-teammates)
- [5. Project Status Checklist (Done vs Remaining)](#5-project-status-checklist-done-vs-remaining)
- [6. Pre-Locked Shared ID Tables (Do Not Rename or Renumber)](#6-pre-locked-shared-id-tables-do-not-rename-or-renumber)
- [7. Independent Task Packages](#7-independent-task-packages)
- [8. Final Merge and Traceability (Saad)](#8-final-merge-and-traceability-saad)
- [9. Cross-Review and Submission Checklist (All Four)](#9-cross-review-and-submission-checklist-all-four)

---

## 1. Current Repository Documents (Only Sources to Use)

Work **only** from the files currently present in this repository:

| File | Location | Purpose for Deliverable 4 |
| :--- | :--- | :--- |
| [`APP_OVERVIEW.md`](APP_OVERVIEW.md) | `guide/APP_OVERVIEW.md` | Sole source of truth for product scope, roles, features, data fields, privacy rules, quality targets and build order |
| [`DOCUMENTATION_STANDARD.md`](DOCUMENTATION_STANDARD.md) | `guide/DOCUMENTATION_STANDARD.md` | Writing rules, British English, fixed terms, requirement codes, diagram rules, Word/PDF submission formatting and Section 10 checklist |
| [`DOCUMENTATION_INDEX.md`](DOCUMENTATION_INDEX.md) | `guide/DOCUMENTATION_INDEX.md` | Target filenames under `docs/` and SRS/SDS marking-sheet mapping |
| [`CONTRIBUTING.md`](../CONTRIBUTING.md) | `CONTRIBUTING.md` | Git branching, commit and pull request workflow |
| [`README.md`](../README.md) | `README.md` | Repository overview and structure |
| BNU logos | `assets/bnu-logo/` | University logo files for the final Word/PDF cover page |

**Important:** No earlier deliverables exist in this repository. Start fresh from the files in `guide/`. All new Deliverable 4 Markdown files go into `docs/` (currently empty).

---

## 2. Rules That Prevent Contradictions (Non-Negotiable)

Every team member must follow these rules without exception:

1. **Single source of product facts:** `guide/APP_OVERVIEW.md` decides what DailyKhata does. Do not add features, limits or numbers that are not written there.
2. **Exclude optional features:** Leave Section 17 Optional features (Urdu, User exports, saved receipt photo archive, category renaming, spending charts, two-month comparison, copy last month's budget, user-made categories, offline drafts, reminders and household summary export) out of Deliverable 4. Reminder: the **Admin** `CSV` and `PDF` export is **Must Have**; the **User** export is **Should Have** (Optional).
3. **Admin role is agreed scope:** The **Admin** role and **Admin Dashboard** must appear across requirements, use cases, user stories, data and wireframes.
4. **Nothing is built or tested yet:** Do not describe any feature as working, deployed or tested. Speed, load, usability and accuracy figures in Section 16 of `guide/APP_OVERVIEW.md` are **targets**, not measured results.
5. **No invented research facts:** Example people in Section 3.1 of `guide/APP_OVERVIEW.md` are personas, not real research participants. Background research consists of 22 interviews and surveys plus informal observation, with no raw transcripts or consent forms available. Do not invent quotes or percentages.
6. **Handle gaps honestly:** If something is missing or unclear, write `TO BE DECIDED: <question>` and flag it in the team chat. Do not guess. Label unapproved technical choices (such as the software process model or external email service) as **Proposed** until the team approves them and records them in `docs/DECISIONS_LOG.md`.
7. **Language and fixed terms:** Use simple British English, zero em dashes (`U+2014`), and the fixed canonical terms from Section 4.1 of `guide/DOCUMENTATION_STANDARD.md`: `DailyKhata`, `User`, `Admin`, `Admin Dashboard`, `Personal Money Assistant`, `Chart of Accounts`, `Product Ledger`, `Upcoming bill`, `Available to spend`, `Draft`, `PKR`, `Rs.`, `Ration`, `Food`.
8. **AI policy:** Team members must review and verify every diagram, software model justification, data rule and prototype themselves before submission.

---

## 3. What Deliverable 4 Covers and Who Owns What (45 Marks)

Deliverable 4 has six parts, split across four team members. Every member pushes their own task branch; Saad performs the single final merge.

| Member | Marks | Git Branch | Deliverable 4 Part(s) | Target Output File / Section |
| :--- | :--- | :--- | :--- | :--- |
| **Aleeza** | 13 | `docs/d4-srs-and-stories` | Part 1: Functional and non-functional requirements<br>Part 2: Software development process model and justification<br>Part 3: User stories | `docs/SRS.md`<br>`docs/USE_CASES_AND_USER_STORIES.md` (`## 2. User Stories`) |
| **Khadijah** | 15 | `docs/d4-use-cases` | Part 4: 23 use cases and PlantUML use case diagrams | `docs/USE_CASES_AND_USER_STORIES.md` (`## 1. Use Cases and Diagrams`) |
| **Saad** | 8 (+ merge) | `docs/d4-data-and-admin-ui` | Part 5: Data and dataset requirements<br>Part 6a: Admin Dashboard wireframes and clickable flow<br>Integration: Final merge, traceability matrix, decisions log and Word/PDF export | `docs/DATA_AND_DATASETS.md`<br>`docs/UI_UX_DESIGN.md` (`## 2. Admin Dashboard Wireframes (Desktop)`)<br>`docs/TRACEABILITY_MATRIX.md`, `docs/DECISIONS_LOG.md` |
| **Zainab** | 9 | `docs/d4-user-prototype` | Part 6b: User app wireframes and clickable prototype | `docs/UI_UX_DESIGN.md` (`## 1. User App Wireframes (Android)`) |

**Total:** 13 + 15 + 8 + 9 = **45 marks**.

---

## 4. How Independent Parallel Work Works (No Waiting on Teammates)

Everyone starts at the same time after the quick alignment check. Nobody waits for another member to finish their draft first.

1. **Pre-locked shared IDs:** Use Case codes (`UC-001` to `UC-023`) and Screen codes (`SC-001` to `SC-017`) are locked in Section 6 below. Do not rename, skip or renumber them.
2. **Common anchor:** Every member links their work directly to the exact section number in `guide/APP_OVERVIEW.md` and the pre-locked `UC-###` / `SC-###` codes.
3. **No cross-waiting for teammate IDs:**
   - **Khadijah** does not wait for Aleeza's `FR` codes. In each use case, she records the `guide/APP_OVERVIEW.md` section and writes `FR: [mapped at merge]`.
   - **Aleeza** does not wait for Khadijah's use case text. She writes `FR`/`NFR` codes from `guide/APP_OVERVIEW.md` and writes `US-001` onwards against the pre-locked `UC-001` to `UC-023` table and her own `FR` codes.
   - **Saad** does not wait for Aleeza or Khadijah. He builds `docs/DATA_AND_DATASETS.md` from `guide/APP_OVERVIEW.md` Sections 7, 13, 14, 15 and 16, and Admin wireframes (`SC-013` to `SC-017`) linked to `UC-017` to `UC-023` (writing `US: [mapped at merge]`).
   - **Zainab** does not wait for Aleeza, Khadijah or Saad. She builds the User app prototype (`SC-001` to `SC-012`) from `guide/APP_OVERVIEW.md` Sections 4 to 12 and 16, linked to `UC-001` to `UC-016` (writing `US: [mapped at merge]`).
4. **One merge at the end:** When all four branches are pushed, Saad combines them into the final `docs/` files, replaces every `[mapped at merge]` placeholder with the real IDs, and populates `docs/TRACEABILITY_MATRIX.md`.

**Rule for avoiding file conflicts:** On shared target files (`docs/USE_CASES_AND_USER_STORIES.md` and `docs/UI_UX_DESIGN.md`), each member writes only their own numbered section (or saves their own draft file on their branch, which Saad pastes into the combined file during merge).

### 4.1 Simple Git Steps for Deliverable 4 (Copy-Paste)

Everyone uses their own branch from the Section 3 table (`docs/d4-srs-and-stories`, `docs/d4-use-cases`, `docs/d4-data-and-admin-ui` or `docs/d4-user-prototype`). Run each command on its own line:

```text
git checkout develop
git pull origin develop
git checkout -b <your-branch>
```

After completing your files:

```text
git status
git add <your-file>
git commit -m "docs: <short summary>"
git push -u origin <your-branch>
```

Once your branch is pushed, open a Pull Request targeting `develop` (`base: develop` <- `compare: <your-branch>`) on GitHub. **Do not merge it yourself:** Saad merges all four branches cleanly into `develop` during the Sunday 4:00 pm to 8:00 pm integration window so nobody has to deal with merge conflicts alone.

See [`../CONTRIBUTING.md`](../CONTRIBUTING.md) for the full Git cheat sheet, VS Code and GitHub Desktop steps, and safe recovery tips.

---

## 5. Project Status Checklist (Done vs Remaining)

### Already Done

- [x] Shared Git repository (`project-part-I`) created with `main` and local `develop` branches and repository guides (`README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `LICENSE`, `.github/pull_request_template.md`).
- [x] Superseded legacy deliverables removed and the three v1.0 base documents added in `guide/` (`APP_OVERVIEW.md`, `DOCUMENTATION_INDEX.md`, `DOCUMENTATION_STANDARD.md`).
- [x] Empty `docs/` folder created for Deliverable 4 and later documents, and BNU logos placed in `assets/bnu-logo/`.
- [x] Pre-locked Use Case table (`UC-001` to `UC-023`) and Screen table (`SC-001` to `SC-017`) defined in Section 6 of this plan so everyone can work in parallel.

### Quick Team Alignment (All Four: Friday 25 December, by 5:00 pm)

- [ ] Each member reads `guide/APP_OVERVIEW.md`, `guide/DOCUMENTATION_STANDARD.md` and `guide/DOCUMENTATION_INDEX.md`.
- [ ] Repository owner pushes `develop` to GitHub (`git push -u origin develop`) and enables branch protection on `main` (require pull request and at least 1 approval; block direct pushes, force pushes and deletion).
- [ ] Team reviews the 14 choices in Section 21 of `guide/APP_OVERVIEW.md`. If any rule changes, update `guide/APP_OVERVIEW.md` first before anyone starts drafting.
- [ ] Team confirms the pre-locked `UC-001` to `UC-023` and `SC-001` to `SC-017` tables in Section 6 (and approves logging `SC-001` to `SC-017` in `docs/DECISIONS_LOG.md`, since `guide/DOCUMENTATION_STANDARD.md` does not define screen codes).
- [ ] Zainab and Saad create one shared Figma file with two separate pages: **User App (Android 360px)** and **Admin Dashboard (Desktop)**.

### Schedule Overview (Parallel Execution)

| Stage | Who | Window | Outcome |
| :--- | :--- | :--- | :--- |
| 1. Quick team alignment | All four | Fri 25 Dec, by 5:00 pm | Scope rules, ID tables and Figma file confirmed |
| 2. Independent parallel work | All four simultaneously | Fri 25 Dec, 5:00 pm to Sun 27 Dec, 4:00 pm | All four task branches complete and pushed |
| 3. Single-owner merge and traceability | Saad | Sun 27 Dec, 4:00 pm to 8:00 pm | Merged `docs/` files, filled ID links, traceability matrix, decisions log, Word/PDF draft |
| 4. Cross-review and submission | All four | Sun 27 Dec, 8:00 pm to 11:00 pm | Cross-reviews finished, errors fixed, Deliverable 4 submitted before Monday |

Warn the group immediately if any task looks like it will miss the Sunday 4:00 pm branch freeze.

---

## 6. Pre-Locked Shared ID Tables (Do Not Rename or Renumber)

### 6.1 Use Cases (`UC-001` to `UC-023`)

Primary actors: **User** and **Admin**. External actors: OCR service, voice-to-text service, AI service, and email service (**Proposed**).

| Use Case | Name | Primary Actor | Diagram Group | `APP_OVERVIEW.md` Section |
| :--- | :--- | :--- | :--- | :--- |
| `UC-001` | Register with consent | User | Account | 4.1, 4.2 |
| `UC-002` | Log in and log out | User | Account | 4.1, 16 |
| `UC-003` | Manage account | User | Account | 4.3 |
| `UC-004` | Delete account | User | Account | 4.3, 16 |
| `UC-005` | Add expense manually | User | Expense entry | 5, 5.1, 6 |
| `UC-006` | Add by quick text | User | Expense entry | 5, 5.1, 6 |
| `UC-007` | Add by voice | User | Expense entry | 5, 5.1, 6 |
| `UC-008` | Scan receipt | User | Expense entry | 5, 5.2, 5.3, 6 |
| `UC-009` | Review and save draft | User | Expense entry | 5, 5.1, 5.2, 5.3, 6 |
| `UC-010` | View home, history and search | User | Tracking and help | 8 |
| `UC-011` | Edit or delete expense | User | Tracking and help | 8, 16 |
| `UC-012` | View Product Ledger | User | Tracking and help | 7.1, 7.2, 7.3 |
| `UC-013` | Manage budgets | User | Tracking and help | 9, 10 |
| `UC-014` | Manage upcoming bills | User | Tracking and help | 10, 11 |
| `UC-015` | Mark bill as paid | User | Tracking and help | 5, 11 |
| `UC-016` | Ask Personal Money Assistant | User | Tracking and help | 12 |
| `UC-017` | Log in as Admin | Admin | Admin | 3.2, 14 |
| `UC-018` | View group statistics and platform health | Admin | Admin | 13.1, 13.2, 13.4, 14 |
| `UC-019` | Build Custom Explorer report | Admin | Admin | 13.3, 13.4, 14 |
| `UC-020` | Export report | Admin | Admin | 13.3, 14 |
| `UC-021` | Manage shared lists | Admin | Admin | 3.2, 6, 13.1, 15 |
| `UC-022` | Manage account status | Admin | Admin | 3.2, 13.1, 14 |
| `UC-023` | View activity log | Admin | Admin | 3.2, 13.1, 14 |

**Required UML relationships:**

- `UC-005`, `UC-006`, `UC-007`, `UC-008` and `UC-015` all `<<include>>` `UC-009` (nothing is saved until the User checks the Draft and taps Save).
- `UC-020` `<<extend>>` `UC-019` (export is an optional step from a Custom Explorer report).

### 6.2 Prototype Screens (`SC-001` to `SC-017`)

**User App (Android, 360px wide, owned by Zainab):**

| Code | Screen | Linked UC(s) | `APP_OVERVIEW.md` Section |
| :--- | :--- | :--- | :--- |
| `SC-001` | Register, privacy policy, group statistics notice and I agree | `UC-001` | 4.1, 4.2 |
| `SC-002` | Email verification, log in and password reset | `UC-001`, `UC-002` | 4.1, 4.3, 16 |
| `SC-003` | Home | `UC-010` | 8, 9, 10 |
| `SC-004` | Manual, quick text and voice entry | `UC-005`, `UC-006`, `UC-007` | 5, 5.1 |
| `SC-005` | Receipt capture and loading | `UC-008` | 5, 5.2, 16 |
| `SC-006` | Draft review | `UC-009` | 5, 5.1, 5.2, 5.3, 6 |
| `SC-007` | History, search, edit and delete | `UC-010`, `UC-011` | 8 |
| `SC-008` | Product Ledger | `UC-012` | 7.1, 7.2, 7.3 |
| `SC-009` | Budgets and Available to spend | `UC-013` | 9, 10 |
| `SC-010` | Upcoming bills and Mark as paid | `UC-014`, `UC-015` | 10, 11 |
| `SC-011` | Personal Money Assistant | `UC-016` | 12 |
| `SC-012` | Account and account deletion | `UC-003`, `UC-004` | 4.3, 16 |

**Admin Dashboard (Desktop, owned by Saad):**

| Code | Screen | Linked UC(s) | `APP_OVERVIEW.md` Section |
| :--- | :--- | :--- | :--- |
| `SC-013` | Admin log in with two-step login | `UC-017` | 3.2, 14 |
| `SC-014` | Overview, Geography, Products and Brands, Stores | `UC-018` | 13.1, 13.2, 13.4, 14 |
| `SC-015` | Timing, Spending and Prices, Behaviour and Baskets, Platform Quality | `UC-018` | 13.1, 13.2, 13.4, 14 |
| `SC-016` | Custom Explorer and export | `UC-019`, `UC-020` | 13.3, 13.4, 14 |
| `SC-017` | Catalogues, Account Status and Audit Log | `UC-021`, `UC-022`, `UC-023` | 3.2, 13.1, 14 |

---

## 7. Independent Task Packages

Each package below is self-contained. Follow your own section without waiting on teammates.

### 7.1 Aleeza: Requirements, User Stories and Software Process Model (13 Marks)

- **Inputs:** `guide/APP_OVERVIEW.md` (Sections 1 to 16, 18 to 20), `guide/DOCUMENTATION_STANDARD.md` (Sections 5 and 6), Section 6.1 of this plan.
- **Branch:** `docs/d4-srs-and-stories`
- **Outputs:**
  1. `docs/SRS.md` (requirements and software process model)
  2. `## 2. User Stories` section for `docs/USE_CASES_AND_USER_STORIES.md` (save inside `docs/USE_CASES_AND_USER_STORIES.md` on your branch, leaving a placeholder comment for Section 1 so Saad can merge Khadijah's section cleanly)

**Checklist:**

- [ ] **Functional requirements (`FR-AREA-###`):** Write requirements using **only** the 13 Must Have area codes from Section 6.2 of `guide/DOCUMENTATION_STANDARD.md`: `AUTH`, `ENTRY`, `OCR`, `CAT`, `COA`, `LEDGER`, `PRICE`, `BUD`, `BILL`, `AI`, `ADMIN`, `ANLY`, `PRIV`. Do **not** include Optional area codes `LOC` or `EXP`.
- [ ] **Requirement format:** Use the 5-field layout from Section 6.3 of `guide/DOCUMENTATION_STANDARD.md`: Code and title, Statement (using `shall`), Priority (`Must Have`), Source (exact section of `guide/APP_OVERVIEW.md`), and Acceptance criteria (including error cases).
- [ ] **Non-functional requirements (`NFR-QUALITY-###`):** Write requirements for `SEC`, `PERF`, `USAB`, `COMP` and `REL` using the exact targets in Section 16 of `guide/APP_OVERVIEW.md`. State clearly that these are targets, not measured results.
- [ ] **Business requirements (`BR-###`):** Include concise business requirements grounded in Sections 1 to 3 of `guide/APP_OVERVIEW.md` if required by the official SRS marking sheet.
- [ ] **No duplicate or reused codes:** Check every code appears once.
- [ ] **User stories (`US-001` onwards):** Write at least one story per Use Case (`UC-001` to `UC-023`) using the format `As a [User/Admin], I want to ..., so that ...`. Link each story to its pre-locked `UC-###` code and your `FR` codes. Mark required features **Must Have** (including Admin `CSV` and `PDF` export). Include testable acceptance criteria using exact overview numbers (for example: 80% and 100% budget alerts, 10 MB image limit, 10 users and 20 purchases k-anonymity minimum, 5 failed logins in 15 minutes).
- [ ] **Software development process model (in `docs/SRS.md`):** Propose and justify a model. **Incremental** is a candidate (**Proposed**) because Section 20 of `guide/APP_OVERVIEW.md` already defines a six-step build order. Justify your choice against requirement stability, two semesters, four students, scope risk (Version 1 is large), supervisor feedback and technical complexity. Map the six build steps from Section 20 to increments. Note that the approved choice will be logged in `docs/DECISIONS_LOG.md` and expanded in `docs/SDS_ARCHITECTURE.md` later.
- [ ] Add a standard metadata table (Version, Date, Status: `Draft`, Authors) at the top of `docs/SRS.md`.

**Done when:** Every Must Have feature has testable `FR`/`NFR` codes, all 23 pre-locked `UC`s have user stories, the software model justification is complete, and branch `docs/d4-srs-and-stories` is pushed.

---

### 7.2 Khadijah: Use Cases and PlantUML Diagrams (15 Marks)

- **Inputs:** `guide/APP_OVERVIEW.md` (Sections 3 to 16), `guide/DOCUMENTATION_STANDARD.md` (Sections 4 and 7), Section 6.1 of this plan.
- **Branch:** `docs/d4-use-cases`
- **Output:** `## 1. Use Cases and Diagrams` section for `docs/USE_CASES_AND_USER_STORIES.md` (no need to wait for Aleeza's `FR` codes or user stories)

**Checklist:**

- [ ] Write all 23 use cases (`UC-001` to `UC-023`) using the exact IDs, names, actors and diagram groups in Section 6.1.
- [ ] For **every** use case, include:
  - ID and title
  - `APP_OVERVIEW.md` section reference
  - `FR` link placeholder: `FR: [mapped at merge]`
  - Primary actor and any secondary/external actors (mark external email service as **Proposed**)
  - Trigger
  - Pre-conditions
  - Main success scenario (numbered steps)
  - Alternative and error flows
  - Post-conditions
- [ ] Enforce required relationships: `UC-005` to `UC-008` and `UC-015` all `<<include>>` `UC-009`; `UC-020` `<<extend>>` `UC-019`.
- [ ] Cover key error flows from `guide/APP_OVERVIEW.md`:
  - Receipt scan fails or exceeds 60 seconds (retry or manual entry)
  - Invalid file type or image larger than 10 MB
  - Future purchase date rejected
  - Zero or negative expense amount rejected
  - Possible duplicate expense warning (same store, date and total)
  - Edit conflict warning when an expense changed elsewhere
  - Login throttled after 5 failed tries in 15 minutes (without revealing whether the email exists)
  - Budget warning at 80% and alert at 100% (saving still allowed)
  - Admin query or cell hidden for privacy (k-anonymity or suppression, never shown as `0`)
- [ ] Draw **4 UML Use Case Diagrams in PlantUML** matching the diagram groups in Section 6.1:
  1. Account (`UC-001` to `UC-004`)
  2. Expense entry (`UC-005` to `UC-009`)
  3. Tracking and help (`UC-010` to `UC-016`)
  4. Admin (`UC-017` to `UC-023`)
- [ ] On each PlantUML diagram: add a titled system boundary, place actors outside the boundary, label `<<include>>` and `<<extend>>` arrows clearly, confirm names match the text exactly, and write a short plain explanation beneath each diagram.

**Done when:** All 23 use cases and 4 PlantUML diagrams are complete, text matches diagram labels, and branch `docs/d4-use-cases` is pushed.

---

### 7.3 Saad: Data and Dataset Requirements + Admin Dashboard Wireframes (8 Marks)

- **Inputs:** `guide/APP_OVERVIEW.md` (Sections 3.2, 5.3, 6, 7, 13, 14, 15, 16, 19 and 20), `guide/DOCUMENTATION_STANDARD.md` (Sections 4 and 7), Section 6.2 of this plan.
- **Branch:** `docs/d4-data-and-admin-ui`
- **Outputs:**
  1. `docs/DATA_AND_DATASETS.md`
  2. `## 2. Admin Dashboard Wireframes (Desktop)` section for `docs/UI_UX_DESIGN.md`
  3. Admin Dashboard pages in the shared Figma file

**Checklist for Data (`docs/DATA_AND_DATASETS.md`):**

- [ ] Build a data dictionary for **every** data group in Section 15 of `guide/APP_OVERVIEW.md` (field name, data type, validation rule, source / whether optional or required).
- [ ] Keep personal tables clearly separate from anonymous statistics tables per Section 14 (noting the isolated Admin database account that cannot read personal tables).
- [ ] List all **15 receipt item fields** from Section 7.2 with exact names: `product_name`, `brand`, `canonical_product_type`, `merchant`, `date`, `quantity`, `unit`, `unit_price`, `discount`, `net_rate`, `line_total`, `category`, `category_level_account`, `receipt_id`, `original_text`.
- [ ] Describe high-level relationships between data groups in text and a table (note that the full ERD belongs in `docs/DATABASE_DESIGN.md` later).
- [ ] Document data integrity rules: amount above zero with up to 2 decimal places, no future dates, items plus tax/service/rounding/adjustments equal the bill total exactly, whole-bill discounts shared proportionally (leftover paisa to largest item), equal debits and credits in double-entry bookkeeping, unknown quantity never guessed as `1`, and distinct brands or pack sizes never merged.
- [ ] Document retention and deletion rules: deleted items hidden immediately, live data and photos erased within 24 hours, deleted expenses and accounts leave Admin statistics within 24 hours, backups expire within 30 days, and chat history kept until the User deletes it or deletes their account.
- [ ] Describe the **20 clear English printed receipts test set** and targets (at least 85% final totals and 70% item lines correct before edits). Mark source, licence and preparation as `TO BE DECIDED`.
- [ ] Describe synthetic Admin demo data across areas such as DHA, Bahria Town and Johar Town, clearly labelled **Synthetic Demo Mode**.
- [ ] State that the team does **not** train its own OCR or AI models.
- [ ] Mark storage volume as `TO BE DECIDED` (note that 10 accounts with 1,000 expenses each is a test load target, not a storage estimate).
- [ ] Add a standard metadata table (Version, Date, Status: `Draft`, Authors) at the top of `docs/DATA_AND_DATASETS.md`.

**Checklist for Admin Dashboard Wireframes (`SC-013` to `SC-017`):**

- [ ] Design desktop wireframes and clickable flow in Figma for `SC-013` to `SC-017`, linked to `UC-017` to `UC-023` (write `US: [mapped at merge]`).
- [ ] On every chart and table, show all 4 required elements from Section 13.4: (1) short plain summary of the main point, (2) active filters and time period, (3) data coverage note (for example, "64% of receipts had an area"), and (4) clear privacy note when hidden for privacy (never shown as `0`).
- [ ] Show the **Synthetic Demo Mode** label on demo data screens.
- [ ] Confirm no Admin screen exposes an individual User's expenses, receipts, photos, notes, budgets, bills or chats.
- [ ] Export screen images and write short explanations for Section 2 of `docs/UI_UX_DESIGN.md`.

**Done when:** `docs/DATA_AND_DATASETS.md` is complete, all 5 Admin screens (`SC-013` to `SC-017`) are clickable in Figma and documented, and branch `docs/d4-data-and-admin-ui` is pushed.

---

### 7.4 Zainab: User App Wireframes and Clickable Prototype (9 Marks)

- **Inputs:** `guide/APP_OVERVIEW.md` (Sections 3.1, 4 to 12 and 16), `guide/DOCUMENTATION_STANDARD.md` (Sections 4 and 7), Section 6.2 of this plan.
- **Branch:** `docs/d4-user-prototype`
- **Outputs:**
  1. `## 1. User App Wireframes (Android)` section for `docs/UI_UX_DESIGN.md`
  2. User App pages in the shared Figma file

**Checklist:**

- [ ] Design Android wireframes (`360px` wide) and clickable end-to-end flows in Figma for all 12 screens (`SC-001` to `SC-012`) listed in Section 6.2.
- [ ] Link each screen to its pre-locked `UC-###` code(s) from Section 6.2 and write `US: [mapped at merge]` (no need to wait for Aleeza).
- [ ] Design the mandatory sign-up consent flow on `SC-001`: privacy policy link, separate plain-language group statistics notice (always on, no opt-out toggle), and explicit **I agree** button.
- [ ] Show all required UI states across the prototype:
  - Empty history state
  - Field validation errors (zero/negative amount, future date)
  - Receipt scanning loading state and scan-failed retry / manual fallback (at 60 seconds)
  - Possible duplicate expense warning
  - Edit conflict warning
  - Budget 80% warning and 100% alert (without blocking saving)
  - `Over by Rs. X` state for Available to spend
  - Bad internet / failed service error state
- [ ] Check readability at **150% text size** with **no horizontal scrolling** (Section 16 of `guide/APP_OVERVIEW.md`).
- [ ] Keep hidden bookkeeping hidden: never display account codes, debits, credits, journals, or cash/bank balances.
- [ ] Do not include Optional Section 17 features (Urdu toggle, User export button, saved receipt photo archive, etc.).
- [ ] Export screen images and write short navigation and screen explanations for Section 1 of `docs/UI_UX_DESIGN.md`.

**Done when:** All 12 User app screens (`SC-001` to `SC-012`) are clickable end-to-end in Figma, required states are visible, screen notes are written, and branch `docs/d4-user-prototype` is pushed.

---

## 8. Final Merge and Traceability (Saad)

**Window:** Sunday 27 December, 4:00 pm to 8:00 pm.

1. Review and merge the four Deliverable 4 pull requests (`docs/d4-srs-and-stories`, `docs/d4-use-cases`, `docs/d4-data-and-admin-ui`, `docs/d4-user-prototype`) into **`develop`**, assemble the four combined files in `docs/`, and then delete the four merged task branches:
   - `docs/SRS.md` (from Aleeza)
   - `docs/USE_CASES_AND_USER_STORIES.md` (Khadijah's Section 1 + Aleeza's Section 2)
   - `docs/DATA_AND_DATASETS.md` (from Saad)
   - `docs/UI_UX_DESIGN.md` (Zainab's Section 1 + Saad's Section 2)
2. Replace every `[mapped at merge]` placeholder with the real cross-linked IDs (`FR-AREA-###`, `UC-###`, `US-###`, `SC-###`).
3. Create `docs/TRACEABILITY_MATRIX.md` linking every row across all work packages and confirm zero orphan requirements, use cases, user stories or screens:

   | Requirement | Use Case | User Story | Data Group | Screen |
   | :--- | :--- | :--- | :--- | :--- |
   | `FR-ENTRY-001` | `UC-005` | `US-005` | Expense | `SC-004` |
   | `FR-OCR-001` | `UC-008` | `US-008` | Expense, Receipt item | `SC-005` |

   *(Example rows only. Replace with the actual codes from Aleeza's `docs/SRS.md` during merge.)*

4. Create `docs/DECISIONS_LOG.md` recording:
   - Approval of screen codes `SC-001` to `SC-017`
   - Approved software development process model (and increment mapping)
   - Any changes confirmed during the Section 21 review of `guide/APP_OVERVIEW.md`
5. Ensure every file in `docs/` starts with a standard metadata table (Version, Date, Status, Authors) and lists all open `TO BE DECIDED` questions together.
6. After the Section 9 cross-review passes on `develop`, open a milestone Pull Request from `develop` into protected `main` (`base: main` <- `compare: develop`), obtain team approval, merge to `main` (keeping `develop`), and convert the approved Markdown to Word or PDF following Section 8 of `guide/DOCUMENTATION_STANDARD.md` (A4 portrait, Times New Roman 12 pt, cover page using `assets/bnu-logo/`, document control, Table of Contents, captions and page numbers, or university rules if different).

---

## 9. Cross-Review and Submission Checklist (All Four)

**Window:** Sunday 27 December, 8:00 pm to 11:00 pm.

### Cross-Review Assignments

Each member reviews another member's work (never only their own):

- **Aleeza** reviews Data (`docs/DATA_AND_DATASETS.md`)
- **Khadijah** reviews Prototypes (`docs/UI_UX_DESIGN.md` and shared Figma file)
- **Saad** reviews Requirements, User Stories and Software Model (`docs/SRS.md` and Section 2 of `docs/USE_CASES_AND_USER_STORIES.md`)
- **Zainab** reviews Use Cases and PlantUML Diagrams (Section 1 of `docs/USE_CASES_AND_USER_STORIES.md`)

### Final Checks Before Submission

- [ ] Every feature, limit and number matches `guide/APP_OVERVIEW.md`; no Section 17 Optional features slipped in.
- [ ] The Admin role and Admin Dashboard appear in requirements, use cases, user stories, data and wireframes.
- [ ] Zero em dashes (`U+2014`), zero repeated codes, consistent fixed terms and simple British English across all files.
- [ ] Nothing is claimed as built, tested or measured without proof in the repository.
- [ ] All `TO BE DECIDED` items are listed clearly for the team and supervisor.
- [ ] All cross-links in `docs/TRACEABILITY_MATRIX.md` match the merged documents, with no `[mapped at merge]` placeholders left behind.
- [ ] Team members have personally checked all diagrams, software model justifications, data rules and prototypes, as required by AI policy.
- [ ] All six Deliverable 4 parts match the official marking sheet.
- [ ] Word/PDF export follows Section 8 of `guide/DOCUMENTATION_STANDARD.md` (or university rules): Table of Contents, captions and page numbers updated, with no cut-off text, lonely headings or broken tables.
- [ ] Submitted on Sunday 27 December 2026 before Monday.
