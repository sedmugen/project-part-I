# DailyKhata

DailyKhata is a planned mobile-first personal and household expense management application for users in Pakistan (`PKR`, Pakistan time `Asia/Karachi`), paired with a separate desktop **Admin Dashboard** for anonymous group analytics.

## Project status

DailyKhata is currently in the planning and documentation stage. No application code, server, database, Admin Dashboard or software release exists in this repository yet.

The team and supervisor have agreed to the product scope, including the Admin role, in [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) (Version 1.0 Final, 23 December 2026). Section 21 of that file lists detailed choices for the team to review and confirm.

The next step is to write the planned specification and design documents in `docs/` in the order given in [`guide/DOCUMENTATION_INDEX.md`](guide/DOCUMENTATION_INDEX.md), record final technology choices in `docs/DECISIONS_LOG.md`, and then implement the system following the six-step build order in the overview.

All capabilities listed below describe planned Version 1 or optional scope, not built or tested features. Speed, load, usability and accuracy figures in the overview are targets, not measured results.

## FYP context and team

This is a BS Computer Science Final Year Project at **Beaconhouse National University**, academic year **2026-2027**.

- **Team:** Saad Mughal, Khadijah Zahoor, Zainab Ali Baig, Aleeza Qaiser
- **Supervisor:** Nouman Ali

## Source of truth and documentation

Markdown in Git is the authoritative source format. Word and PDF submissions are generated only after the Markdown content is approved, following Section 8 of [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md).

Start with the three base documents in `guide/`:

| Document | Purpose |
| :--- | :--- |
| [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) | Sole source of truth for what DailyKhata is and does, including roles, features, privacy rules, technology candidates, risks and build order |
| [`guide/DOCUMENTATION_INDEX.md`](guide/DOCUMENTATION_INDEX.md) | Catalogue of all 20 planned documents (16 Must Have, 3 Good to Have, 1 Only If Needed), writing order, and SRS (16 activities) and SDS (10 activities) marking-sheet mapping |
| [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md) | Writing rules, British English, fixed terms, evidence rules, requirement codes, diagram conventions, submission formatting, change control and completion checklist |
| [`guide/TEAM_PLAN.md`](guide/TEAM_PLAN.md) | Deliverable 4 team work plan covering ownership, phases, use cases, prototype screens and hand-off rules |

The `docs/` directory is currently empty and is reserved for the 18 remaining planned documents listed in the index (starting with `docs/AI_CONTEXT.md` if used, `docs/DECISIONS_LOG.md`, `docs/SRS.md` and `docs/TRACEABILITY_MATRIX.md`). If any future document disagrees with [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md), update that document or follow the change process in [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md).

## Users, roles and planned scope

DailyKhata defines two separate login roles.

- **User (Android app):** One account belongs to one person, with no shared or family logins. Intended users include homemakers, salaried workers, university students, and small shopkeepers tracking petty cash and supplier receipts only (no customer sales, `udhaar`, inventory or point-of-sale tools). View-only recipients such as a spouse or outside accountant have no login.
- **Admin (separate desktop Admin Dashboard):** Separate accounts created directly by the team, with no self-signup. An Admin views anonymous group statistics, manages shared catalogues, manages basic account status (suspend, reactivate or send a password reset link by email without seeing any spending data), monitors platform health and reads an uneditable audit log. An Admin can never view an individual User's expenses, receipts, photos, notes, budgets, bills or chats, or run free database queries on personal data.

### Version 1 (Must Have) capabilities

- **Accounts and consent:** Email and password sign-up, mandatory in-app agreement to the privacy policy and a separate notice for anonymous group statistics (always on with no opt-out switch; account deletion removes the data), email verification, password change and reset, optional home city and area (never a street address), and account deletion both inside the app and from a web page.
- **Draft-first expense entry:** Five entry methods that always create a **Draft** for review before saving: manual form, quick text, voice (editable transcription), printed English/Latin receipt scanning using OCR (`JPEG` or `PNG`, up to 10 MB), and marking an **Upcoming bill** as paid. Payment method is a **Cash** (default) or **Bank/Card** label only, with no balances shown. Exact bill-total reconciliation, proportional sharing of whole-bill discounts, separate tax and service charge lines, no future-dated expenses, and duplicate warnings are required.
- **Categories and hidden bookkeeping:** Ten default categories (**Ration**, **Food**, **Transport**, **Utilities**, **Healthcare**, **Household Supplies**, **Education**, **Clothing**, **Entertainment** and **Other**), backed by a hidden **Chart of Accounts** and double-entry bookkeeping. Users never see account codes, debits, credits or journals.
- **Product Ledger and price history:** 15 saved fields per receipt item, preserving original receipt text and keeping brand, pack size, clean item name, general product type, category and hidden account separate. Tracks net rate after discount and compares unit prices only when units are known and convertible.
- **History, search, editing and home screen:** Newest-first purchase list, search and filters (date range, category including receipt items, store or item text, and amount range), edit and delete with confirmation and edit-conflict warnings, and a home screen showing monthly total, category totals, expense count, budget status and upcoming bills.
- **Budgets, Available to spend and Upcoming bills:** Overall and per-category monthly budgets with an 80% warning and 100% alert (budgets never block saving). **Available to spend** equals `Budget - Spent this month - Unpaid bills` (current month plus overdue). One-time **Upcoming bills** lower Available to spend without counting as expenses until the User confirms **Mark as paid**.
- **Personal Money Assistant:** Read-only in-app chat helper grounded strictly in the User's own saved records. Answers spending questions, compares categories, periods and product prices, reports budget and bill status, highlights repeated or high spending, and suggests ways to save, while clearly separating facts, calculations and suggestions. It cannot add, edit or delete records, move money or give stock, investment, tax or banking advice.
- **Admin Dashboard and privacy rules:** Desktop website covering Overview, Geography, Products and Brands, Stores, Timing, Spending and Prices, Behaviour and Baskets, Platform Quality, Custom Explorer (safe fixed choices with `CSV` and `PDF` export), Catalogues, Account Status and Audit Log. Mandatory privacy protections include `403 Forbidden` for Admin logins on personal services, separate anonymous tables read by an isolated database account, k-anonymity (at least 10 different users and 20 purchases, never configurable below 5 users), complementary suppression, rounding to the nearest 5, minimum 7-day and 30-day filter windows, city/neighbourhood and 3-hour blocks only, no free text or personal identifiers, 24-hour deletion propagation, two-step Admin login, 15-minute idle logout, query limits and an uneditable audit log.

### Optional scope

- **Should Have:** Urdu language with right-to-left layout and Urdu assistant questions, User `CSV` and/or `PDF` export (with formula-injection protection), renaming standard categories without breaking bookkeeping, spending charts, two-month comparison screen, saved receipt photo archive, and copying last month's budget.
- **Could Have:** User-made categories linked to hidden accounts, offline drafts for manual, text or voice entries, daily expense reminders, and an exportable household summary to share with family.

### Future scope and out of scope

- **Future scope (not promised):** Bank, card and wallet syncing; shared family accounts; store e-receipts; repeating bills and scheduled payments; spending predictions; machine-learning alerts; extra languages and currencies; shop business tools; and splitting the Admin role into multiple levels.
- **Out of scope (never included):** Bank, card, Easypaisa or JazzCash integrations; reading bank SMS messages; sending or receiving money or paying bills; shop sales, `udhaar`, inventory, payroll, cash register or company systems; tax filing, legal audits or certifications (`PCI DSS`, `SOC 2`, `ISO 27001`); investment, tax or banking advice; support for millions of users; offline OCR or AI; and any Admin view of one person's private data.

The team's background research consists of 22 interviews and surveys plus informal observation; raw transcripts and consent forms are not stored in this repository, so quotes and percentages are not invented or cited from them.

## Planned technology and build order

No technology stack has been finalised yet. Open choices from Section 19 of [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) include:

- **User app:** Android first (iPhone and a user website are not in Version 1). Mobile framework undecided: Flutter or React Native.
- **Admin:** Separate desktop website with its own `/admin/*` services.
- **Server:** Undecided: Python FastAPI or Node.js.
- **Database:** Undecided: PostgreSQL or SQLite (must support enforcing isolated Admin database access).
- **OCR:** Undecided: Google Cloud Vision or Tesseract.
- **Voice to text:** Undecided: Android speech tool or cloud service.
- **AI model:** Undecided (Google Gemini is a candidate).
- **Hosting and file storage:** Undecided.

The team does not plan to train custom OCR or AI models or use big data tools (Spark, Hadoop or Kafka).

Once the specification and design are ready, implementation follows the six-step build order in Section 20 of [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md): (1) accounts, roles, consent, data structure, catalogues and bookkeeping; (2) five entry methods, review screen, history, search and Product Ledger; (3) budgets, upcoming bills and Personal Money Assistant; (4) Admin login, audit log, privacy service, main dashboard, catalogue and account screens; (5) Custom Explorer, comparisons and exports; and (6) advanced insights (bought together, repeat cycles, seasons and price rises by area).

## Repository structure

```text
project-part-I/
|-- .github/
|   `-- pull_request_template.md        Pull request review checklist
|-- assets/
|   `-- bnu-logo/                        Beaconhouse National University logo assets
|       |-- BNU Logo XXL Black smol@0.1x.png
|       `-- BNU Logo XXL White smol@0.1x.png
|-- docs/                                Planned location for the 18 specification and design docs (currently empty)
|-- guide/                               Base project authority documents and D4 work plan
|   |-- APP_OVERVIEW.md                  Sole source of truth for product scope and rules
|   |-- DOCUMENTATION_INDEX.md           20-document index, writing order and marking-sheet map
|   |-- DOCUMENTATION_STANDARD.md        Writing, coding, diagram, submission and review rules
|   `-- TEAM_PLAN.md                     Deliverable 4 ownership, phases and hand-off plan
|-- CODE_OF_CONDUCT.md                   Team and contributor conduct expectations
|-- CONTRIBUTING.md                      Branching, review, documentation and testing workflow
|-- LICENSE                              MIT License
|-- README.md                            Repository overview and starting point
|-- SECURITY.md                          Private vulnerability reporting and planned security controls
|-- .gitattributes                       Line-ending and binary file rules
`-- .gitignore                           Ignored OS, editor, cache and local secret files
```

Git does not track empty directories, so `docs/` will appear in fresh clones once its first tracked file is added.

## Setup and development

For now, clone the repository and read the three base documents in `guide/`. There are no application installation, build or test commands yet.

After the team selects the technology stack and records decisions in `docs/DECISIONS_LOG.md`, reproducible setup instructions, runtime versions, a sanitised `.env.example` template and build/test commands will be added to `docs/SETUP_AND_CODING_GUIDE.md` and this README.

## Contribution workflow and documentation rules

- Create short-lived task branches from `develop`, open pull requests targeting `develop` using [`.github/pull_request_template.md`](.github/pull_request_template.md), and obtain approval from at least one teammate before merging. Promote completed, reviewed milestones from `develop` into protected `main` via pull request (do not commit directly to `main`, delete `develop`, or force push shared branches; branch protection is configured by the repository owner on GitHub).
- Write in simple British English, use the fixed DailyKhata terminology, and do not use em dash characters (`U+2014`).
- Use the approved requirement and artefact codes from [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md): `BR-###`, `FR-[AREA]-###`, `NFR-[QUALITY]-###`, `UC-###`, `US-###` and `TC-###`.
- For product changes, update [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) first, record the change in `docs/DECISIONS_LOG.md`, and then update affected documents and `docs/TRACEABILITY_MATRIX.md`.
- Use synthetic or anonymised data only. Keep credentials, real receipts, personal records and private contact details out of commits, issues and reviews.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full contribution workflow, [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for conduct expectations, and [`SECURITY.md`](SECURITY.md) for private security and privacy reporting.

## Licence

Original DailyKhata software and project-authored documentation are licensed under the [MIT License](LICENSE). Institutional and third-party materials, including the Beaconhouse National University logos in `assets/bnu-logo/` and any externally authored references, retain their respective rights and notices and are not relicensed under MIT.
