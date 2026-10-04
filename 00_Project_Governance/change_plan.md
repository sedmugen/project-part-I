# DailyKhata Change Plan: Defense Baseline Updates

## 1. Overview and Purpose

This document details the complete change plan for the DailyKhata Final Year Project deliverables (`01_Deliverable_1/D1.md`, `02_Deliverable_2/D2.md`, and `03_Deliverable_3/D3.md`) and project governance files (`00_Project_Governance/`).

No deliverable files are modified by this plan. Per project safety rules, original files must be copied to `archive/` before applying edits.

### Guiding Rules Applied
- Plain English, short sentences, and simple words.
- Zero em dashes across all sections.
- No inflated words (e.g. "boasts", "showcases").
- No invented facts, numbers, or unverified claims. TODO is marked where empirical data or exact thresholds need team/supervisor confirmation.
- All features are described as proposed, never built or tested.
- Requirement IDs and scope IDs remain stable, with new sequential IDs assigned for added capabilities.
- Budgeting and upcoming payments are explicitly classified as project design decisions, not interview findings.

---

## 2. Inventory of Required Changes

### Change 1: Voice Entry Elevated to Must Have
- **Scope Change:** Voice-based cash expense entry (`SC-10` / legacy `SS-01` / `FR-OPT-01`) moves from Should Have to Must Have.
- **Rationale:** Elevated to core capture route alongside manual quick entry and text entry to reduce typing friction.

### Change 2: Fieldwork Scope Clarification
- **Text Change:** State that 22 interviews and surveys were completed, nothing more. Keep the three qualitative quotes (Ayesha Tariq, Hamza Sheikh, Usman Raza) as illustrative examples.
- **Clarification:** Remove wording that describes the research as only three interviews or one week of informal observation. State that 22 interviews and surveys were done, and do not invent additional demographic numbers or statistical breakdowns.

### Change 3: Budgeting Elevated to Must Have (Design Decision)
- **Scope Change:** Remove budgeting from Future Scope and establish it as core Must Have capabilities, with one Should Have feature.
- **Nature of Requirement:** Explicitly documented as a project-team design decision, not an interview finding.
- **Capabilities Included:**
  - Set, edit, and delete overall monthly budgets and per-category monthly budgets (Must Have).
  - Calculate and display spent amount, remaining balance, and percentage used (Must Have).
  - In-app warning alerts and exceeded alerts, proposed at 80% and 100% thresholds (marked TODO for supervisor confirmation) (Must Have).
  - Formula: `Available to spend = budget - spent - unpaid upcoming payments` (Must Have).
  - Conversational budget queries handled by the read-only AI Financial Assistant (Must Have).
  - Copy previous month's budget forward into current month (Should Have).

### Change 4: Upcoming Payments as Must Have (Design Decision)
- **Scope Change:** Add upcoming payment tracking as a core Must Have capability.
- **Nature of Requirement:** Explicitly documented as a project-team design decision, not an interview finding.
- **Capabilities Included:**
  - Record known future payments with name, expected amount, due date, and expense category (Must Have).
  - Non-expense state: An upcoming payment is not counted as an expense while unpaid (Must Have).
  - Explicit confirmation transition: When the user confirms payment, the item converts into a normal expense draft for review and saving (Must Have).
  - Status tracking: Past-due items are flagged visually. Past-due items are never automatically recorded as expenses (Must Have).
  - Boundary: Strictly one-off scheduled items. No automatic recurring payments, automated bank withdrawals, or auto-posting schedules (Must Have).

### Change 5: Accounting Base Layer Invariance
- **Scope Change:** Make double-entry bookkeeping a strict Must Have foundation for all records, stored as expenses, liabilities, or assets (such as cash).
- **Text Changes:**
  - Remove tentative qualifiers such as "wherever implemented", "if selected", and "remains a design decision".
  - Replace "not full accounting software" with: "a proper accounting foundation for personal and household expenses, with no business modules (payroll, sales, inventory, tax filing)".
  - Clarify that DailyKhata primarily focuses on expenses. Liabilities are rare and handled strictly for specific cases (unpaid bills, borrowed money).
  - End-user protection: Users never see account codes, debits, credits, or raw journal entries.
  - Update Out of Scope registers to match this exact boundary.

### Change 6: Purchase-Line Record and Product Ledger
- **Data Model Change:** Each receipt line item is stored as an individual purchase-line record containing:
  - Product name, brand, canonical product type, merchant, date, quantity, unit, unit price, discount, net rate, line total, expense category, internal account, receipt ID, and original OCR text.
- **New Feature:** Add a dedicated product ledger view displaying purchase lines across time.
- **Account Linking:** Products link to category-level expense accounts, not individual accounting accounts per product.

### Change 7: Line-Item Discounts and Net Price History
- **Rule Change:** Discounts are recorded directly on the purchase line item.
- **Rule Change:** Item-level price history tracks the net unit price (unit price after item discount), preventing distorted price trends.

### Change 8: Competitor Matrix Update
- **Status:** Handled as a separate comparison update, noting that exploratory testing is updated without making unsupported superiority claims.

---

## 3. Detailed Change Plan by File and Section

### 3.1 `01_Deliverable_1/D1.md`

#### Section 2: Market and User Context
- **Old Text (lines 17-18):**
  > "The reported project research consists of three interviews, informal observation and an examination of existing applications. It highlights repetitive entry, delayed recording and concern about incorrect categories. These qualitative findings support the proposed workflow, but do not establish market size, widespread adoption or the superiority of DailyKhata over current products. Detailed evidence and limitations appear in Deliverable 2. [3]"
- **New Text:**
  > "The reported project research consists of 22 interviews and surveys, informal observation and an examination of existing applications. The findings highlight repetitive entry, delayed recording and concern about incorrect categories. Three participant statements are retained as illustrative qualitative examples. These findings support the proposed workflow, but do not establish market size or universal adoption. Detailed evidence and limitations appear in Deliverable 2. [3]"
- **Side Effects:** Replaces the description of "three interviews" with 22 interviews and surveys. Retains the three quotes as qualitative examples.

#### Section 7: Proposed DailyKhata Solution
- **Old Text (lines 81-82):**
  > "Behind these labels, a full internal Chart of Accounts and category-to-account mappings support accounting-compatible expense records. Users are not expected to enter account codes or journals. Wherever double-entry journals are used, they must balance; their implementation remains a design decision. This accounting structure does not turn DailyKhata into full SME accounting software."
- **New Text:**
  > "Behind these labels, a full internal Chart of Accounts and category-to-account mappings support a proper accounting foundation for personal and household expenses, with no business modules (payroll, sales, inventory, tax filing). Every record follows double-entry rules and is stored as an expense, liability or asset (such as cash). The application is mainly about expenses. Liabilities are rare, covering unpaid bills or borrowed money. Users never see account codes, debits, credits or journals. Every journal entry balances. Each receipt item is stored as a purchase-line record with full item details, original text, discounts and net rates. A product ledger lets users view item purchases over time. Products link to category accounts rather than individual accounts per product. Price history uses the net unit price."
- **Old Text (lines 85-87):**
  > "The AI Financial Assistant is specialised in the current user's DailyKhata records. It supports natural-language spending questions, summaries, period comparisons, recurring spending analysis, semantic product comparisons, historical price comparisons, unusually high recorded spending and personalised saving suggestions based on recorded history... Analysis of recurring past spending is included; automatically creating recurring expenses and predictive anomaly detection are future work."
- **New Text:**
  > "The AI Financial Assistant is specialised in the current user's DailyKhata records. It supports natural-language spending questions, summaries, period comparisons, recurring spending analysis, semantic product comparisons, historical price comparisons, unusually high recorded spending, budget status inquiries and personalised saving suggestions based on recorded history... DailyKhata also provides monthly overall and category budgets with spent, remaining and percentage indicators, as well as warning alerts (proposed at 80% TODO) and exceeded alerts (proposed at 100% TODO). Available to spend is calculated as budget minus spent minus unpaid upcoming payments. Users can also log upcoming payments with due dates; these are not expenses until confirmed paid. Budgeting and upcoming payments are project design decisions. Analysis of recurring past spending is included; automatically creating recurring expenses and predictive anomaly detection are future work."
- **Side Effects:** Eliminates "design decision" and "wherever double-entry journals are used". Establishes double-entry as mandatory. Embeds budgeting, upcoming payments, purchase-line records, product ledger, and net price rules into the proposed solution.

#### Section 8: High-Level Scope
- **Old Text (lines 93-98):**
  - Must Have table row includes: `registration... manual quick entry and text-based cash entry; transaction and line-item categorisation... full internal Chart of Accounts, category mappings and accounting-compatible records...`
  - Should Have table row includes: `Voice-based cash entry; English and Urdu localisation; CSV and/or PDF export; custom labels for existing categories; simple spending visualisations; dedicated month-to-month comparison views; receipt image archive.`
  - Could Have table row: `User-created categories; offline draft expense entry; expense reminders; exportable household summaries.`
- **New Text:**
  - Must Have table row: Add `voice-based cash entry; balanced double-entry accounting records across expenses, assets and rare liabilities; purchase-line records with discounts and product ledger; monthly overall and category budgets with alerts and available-to-spend tracking; read-only assistant budget answers; upcoming one-off payment tracking with past-due flags.`
  - Should Have table row: Remove `Voice-based cash entry`. Add `copy previous month's budget`. Keep `English and Urdu localisation; CSV and/or PDF export; custom labels for existing categories; simple spending visualisations; dedicated month-to-month comparison views; receipt image archive.`
  - Could Have table row: Retain `User-created categories; offline draft expense entry; expense reminders; exportable household summaries.`
- **Old Text (line 99):**
  > "Retaining the receipt image beyond processing is Should Have, and permanent image retention is not promised... Dedicated comparison screens are optional, while conversational comparisons through the assistant remain core."
- **New Text:**
  > "Voice cash entry is Must Have alongside manual and text entry. Retaining the receipt image beyond processing is Should Have, and permanent image retention is not promised... Budgeting and upcoming payments are core, while copying the previous month's budget is Should Have."
- **Old Text (line 101):**
  > "...enterprise ERP, complete SME accounting, tax filing..."
- **New Text:**
  > "...business modules such as enterprise ERP, payroll, sales ledgers, inventory, commercial accounting, and tax filing..."
- **Old Text (line 103):**
  > "...Recurring expense creation, budgeting goals, predictive analytics..."
- **New Text:**
  > "...Recurring expense creation, automated payment scheduling, predictive analytics..." (Remove "budgeting goals" from Future Scope).
- **Side Effects:** Alters table rows, counts, and descriptions. Cleans up text mentioning voice as Should Have and budgeting as Future Scope.

---

### 3.2 `02_Deliverable_2/D2.md`

#### Section 1: Introduction
- **Old Text (line 7):**
  > "The analysis uses the interviews, informal observation and existing-system examination reported in the earlier project report. It also uses document analysis to connect those findings with the agreed project scope."
- **New Text:**
  > "The analysis uses the 22 interviews and surveys, informal observation and existing-system examination reported in the earlier project report. It also uses document analysis and engineering design decisions to connect those findings with the agreed project scope."

#### Section 2: Problem Identification
- **Section 2.2 (lines 30-43):**
  - Old text describes "approximately one week of short interviews and informal observation" and identifies three interviewees.
  - New text states that 22 interviews and surveys were completed, exploring recording methods, abandoned tracking, and preferred input. The three quotes from Ayesha Tariq, Hamza Sheikh, and Usman Raza are preserved verbatim as illustrative examples.
  - Old text in line 40 states: "Voice-based expense entry remains Should Have." Replace with: "Voice-based cash entry is elevated to Must Have to provide a fast hands-free capture option."
- **Section 2.5: Key Findings Table (lines 64-72):**
  - Line 67: Main finding "Usman interview statement: Spoken capture is attractive in the reported example." Requirement implication: "Voice cash expense entry as a core Must Have capture route."
  - Line 71: Add row or update project analysis row to explicitly note: "Budgeting, upcoming payments, purchase-line records and mandatory double-entry are project design decisions, not direct interview requests."

#### Section 4: Requirement Elicitation
- **Section 4.1: Interview Findings (lines 127-132):**
  - Old text states: "The reported 10 to 15 minute conversations involved Ayesha, Hamza and Usman."
  - Update to state: "The elicitation included 22 interviews and surveys, with the three reported statements serving as representative examples."
  - Update line 131: Remove "while its Should Have priority allows the minimum system to work without speech recognition." State that voice entry is Must Have.
- **Section 4.3: Existing System Findings (lines 147-150):**
  - Update text to explicitly state that the accounting base layer, purchase-line model, budgeting, upcoming payments, authentication, and AI assistant capabilities derive from project design decisions rather than interview statements.
- **Section 4.4: Requirement Candidates Table (lines 155-169):**
  - Update `DR-03`: "Voice entry: provide voice cash expense entry through editable text and review." Priority changes from **Should Have** to **Must Have**.
  - Update `DR-05`: "Accounting design: maintain a full internal Chart of Accounts, balanced double-entry rules across expenses, assets and rare liabilities, purchase-line records with discounts and product ledger, and stable category-to-account mappings." Priority: **Must Have**.
  - Add `DR-13`: "Budgeting (Design decision): monthly overall and category budgets, spent/remaining/percent indicators, warning and exceeded alerts, available-to-spend tracking, read-only assistant budget answers (Must Have), and copy previous month's budget (Should Have)." Priority: **Must Have / Should Have**.
  - Add `DR-14`: "Upcoming payments (Design decision): record upcoming one-off payments, flag past-due items, deduct unpaid items from available-to-spend, and convert to expense drafts upon user confirmation." Priority: **Must Have**.
- **Section 4.5: Quality Expectations Table (line 181):**
  - Old text: "...and balanced journals wherever used."
  - New text: "...and balanced journals across all committed transactions."

#### Section 5: Scope Summary
- **Old Text (lines 190-194):**
  - Line 190: Remove "Double-entry journals must balance wherever used; selecting double-entry remains an implementation decision."
  - Line 190 New: "Every transaction follows double-entry rules, balancing debits and credits across expenses, assets and rare liabilities. Users never see accounting codes or journals. This provides a proper accounting foundation for personal and household expenses, with no business modules."
  - Line 194: Remove "Voice entry remains Should Have". State that voice entry is Must Have. Remove budgeting from Future Scope list.

#### Section 6: Limitations
- **Old Text (lines 198-202):**
  - Old text states: "There are no observation counts or completed questionnaires. The record contains no reported survey, focus group, prototype trial or benchmark study."
  - New Text: "The record includes 22 interviews and surveys, but raw questionnaires, detailed transcripts, audio recordings and consent forms are not archived in the repository. The findings are therefore reported qualitatively rather than through statistical analysis."

---

### 3.3 `03_Deliverable_3/D3.md`

#### Section 1: Introduction
- **Old Text (line 5):**
  > "The catalogue contains eight business requirements, 33 functional requirements and 18 non-functional requirements."
- **New Counts:** Recount requirements after incorporating new and split functional requirements (detailed in Section 5 below).

#### Section 2: Requirements Sources and Approach
- **Old Text (lines 17-18):**
  - Update to state that elicitation includes 22 interviews and surveys.
  - Reaffirm that budgeting, upcoming payments, purchase-line records, and mandatory double-entry are project design decisions.

#### Section 3: Business Requirements Table
- Update table to reflect new Must Have commitments:
  - `BR-01`: Expand to explicitly include voice entry as a core capture route.
  - `BR-02`: State balanced double-entry accounting foundation and purchase-line tracking.
  - Add or update business requirement for budget management and upcoming payment control (e.g. `BR-09` or expand `BR-03`).

#### Section 4: Functional Requirements
- **Section 4.2: Expense Capture:**
  - Elevate `FR-OPT-01` (Voice Capture) to `FR-CAP-03` (Must Have).
- **Section 4.3: Receipt OCR and Review:**
  - Update `FR-OCR-02`: Specify line-item discount capture, net unit rate calculation, and purchase-line storage.
- **Section 4.4: Categorisation and Accounting:**
  - Update `FR-CAT-02` and `FR-CAT-03`: Mandate double-entry for all transactions. Remove "wherever double-entry is implemented". Enforce balanced journals across expenses, assets (cash), and rare liabilities (unpaid bills, borrowed money). State that products link to category-level accounts.
- **Section 4.5: Product Classification and Price History:**
  - Update `FR-PROD-01` through `FR-PROD-03`: Store one purchase-line record per item with all specified fields (product, brand, type, merchant, date, quantity, unit, unit price, discount, net rate, line total, category, account, receipt ID, original text).
  - Add `FR-PROD-04`: Dedicated product ledger view displaying purchase lines over time.
  - Update `FR-PROD-02`: Item-level price history uses the net unit price.
- **New Section 4.8: Budgeting (Must Have / Should Have):**
  - `FR-BUD-01` (Must Have): Set, edit, and delete monthly overall and per-category budgets.
  - `FR-BUD-02` (Must Have): Calculate and display spent amount, remaining balance, and percentage used per budget.
  - `FR-BUD-03` (Must Have): Generate in-app warning alerts (proposed at 80% TODO) and exceeded alerts (proposed at 100% TODO).
  - `FR-BUD-04` (Must Have): Compute available to spend as `budget - spent - unpaid upcoming payments`.
  - `FR-BUD-05` (Should Have): Copy previous month's budget allocations to the current month.
- **New Section 4.9: Upcoming Payments (Must Have):**
  - `FR-UPAY-01` (Must Have): Create, edit, and delete one-off upcoming payments with name, amount, due date, and category.
  - `FR-UPAY-02` (Must Have): Retain upcoming payments as non-expense obligations until explicit user payment confirmation. Deduct unpaid upcoming payments from available to spend.
  - `FR-UPAY-03` (Must Have): Convert a confirmed payment into a normal expense draft for review and saving.
  - `FR-UPAY-04` (Must Have): Visually flag past-due upcoming payments without automatically posting or recording them as expenses.
- **Section 4.7: AI Financial Assistant:**
  - Update `FR-AI-02`: Assistant answers read-only questions about budgets, remaining spending capacity, and upcoming payment obligations.
- **Section 4.10: Optional Features (formerly 4.8):**
  - Remove voice entry (`FR-OPT-01`).
  - Move copy-budget forward (`FR-BUD-05`) here or keep in budget section with Should Have priority.
  - Renumber or adjust IDs (`FR-OPT-02` through `FR-OPT-11`).

#### Section 5: Non-Functional Requirements
- **Update NFRs for Mandatory Double-Entry and Budgeting:**
  - `NFR-12`: Remove "Journals shall balance wherever used." State: "Every recorded transaction shall generate balanced double-entry accounting records with equal debits and credits."
  - `NFR-13`: Add budget totals, product ledger, and upcoming payment state to the views refreshed upon confirmed edits or deletions.

#### Section 6: Prioritisation Table
- Update counts of Must Have, Should Have, and Could Have across BR, FR, and NFR.

#### Section 7: Traceability Summary
- Add rows for `DR-13` (Budgeting) and `DR-14` (Upcoming Payments).
- Update `DR-03` (Voice) to map to Must Have `FR-CAP-03`.
- Update `DR-05` and `DR-07` mappings to include product ledger and purchase-line requirements.

#### Section 9: Out of Scope
- Update text: DailyKhata provides a proper accounting foundation for personal and household expenses, but excludes all business modules: payroll, sales ledgers, customer credit ledgers (udhaar), inventory management, point-of-sale (POS), and statutory tax filing.

#### Section 10: Future Scope
- Remove budgeting goals and budget alerts from Future Scope.
- Retain automated recurring transaction posting, predictive anomaly detection, and banking APIs.

#### Section 11: Validation and Test Scenarios
- Update existing scenarios and add dedicated scenarios for double-entry balance, purchase-line discount/net price, product ledger, budget warnings/exceeded alerts, available-to-spend calculation, and upcoming payment confirmation/past-due flagging.

---

### 3.4 `00_Project_Governance/` Files

#### `00_Project_Governance/PROJECT_SCOPE.md`
- Elevate `SC-10` (Voice entry) to Must Have in Section 4.1. Remove legacy alias `SS-01` from Secondary Scope (Section 4.2).
- Add `SC-31` (Budgeting: monthly overall/category budgets, alerts, available-to-spend) to Must Have in Section 4.1.
- Add `SS-12` (Copy previous month's budget) to Should Have in Section 4.2.
- Add `SC-32` (Upcoming payments: one-off tracking, past-due flag, conversion to draft) to Must Have in Section 4.1.
- Add `SC-33` (Purchase-line record, line discounts, net rate, product ledger) to Must Have in Section 4.1.
- Update Section 5.1 (Accounting Boundary): Double-entry is mandatory for all transactions. Replace "wherever implemented" with mandatory balanced journals across expenses, assets, and rare liabilities. Replace "not full accounting software" with "a proper accounting foundation for personal and household expenses, with no business modules (payroll, sales, inventory, tax filing)".
- Update Section 5.2 (Semantic Product Intelligence): Add line discount storage, net unit price calculation for price history, and purchase-line data model. Products link to category accounts.
- Update Section 5.3 (AI Assistant): Add read-only budget queries.
- Update Section 6 (Out of Scope) and Section 7 (Future Scope): Remove budgeting; clarify business modules exclusion.

#### `00_Project_Governance/CANONICAL_TERMINOLOGY.md`
- Add canonical terms:
  - `Purchase-line record`: Individual receipt line item storing product, brand, canonical type, merchant, date, quantity, unit, unit price, discount, net rate, line total, category, account, receipt ID, and original text.
  - `Product ledger`: View displaying purchase-line records over time.
  - `Net unit price`: Purchase unit price after deducting line-item discounts; used as the basis for price history.
  - `Budget`: Monthly spending allocation set overall or per category.
  - `Available to spend`: Dynamic spending capacity defined as budget minus spent minus unpaid upcoming payments.
  - `Upcoming payment`: Known future one-off payment obligation; not an expense until confirmed paid.
  - `Double-entry foundation`: Mandatory accounting storage where every transaction balances debits and credits across expenses, assets, or liabilities.

#### `00_Project_Governance/CONSISTENCY_RULES.md`
- Section 2 (Invariant Boundaries):
  - Accounting Boundary: Update to mandate double-entry across all transactions. Prohibit wording that treats double-entry as conditional or a future design choice.
  - Add Budgeting and Upcoming Payment Boundary: Strictly personal/household; one-off upcoming payments only; no automated recurring bank pulls.
- Section 4 (Checklist):
  - Add checklist items for voice as Must Have, 22 interviews and surveys provenance, mandatory double-entry, purchase-line schema, and budget calculations.

#### `00_Project_Governance/DECISION_LOG.md`
- Add new formal decision records:
  - `DEC-21`: Voice-based cash entry elevated to Must Have.
  - `DEC-22`: Fieldwork provenance recorded as 22 interviews and surveys.
  - `DEC-23`: Personal budgeting established as core Must Have capability (Design decision).
  - `DEC-24`: Upcoming payments established as core Must Have capability (Design decision).
  - `DEC-25`: Mandatory double-entry foundation and business module exclusion boundary.
  - `DEC-26`: Purchase-line record schema, product ledger, and net unit price tracking.

---

## 4. Traceability, IDs, and Candidate Mapping

### 4.1 New and Modified Scope IDs (`PROJECT_SCOPE.md`)

| ID | Title | Priority | Category |
| :--- | :--- | :--- | :--- |
| `SC-10` | Voice-based cash expense entry | **Must Have** (promoted from Should Have) | Capture |
| `SC-31` | Monthly personal budgeting and alerts | **Must Have** (new) | Budgeting |
| `SC-32` | Upcoming payment management | **Must Have** (new) | Obligations |
| `SC-33` | Purchase-line records and product ledger | **Must Have** (new) | Product Intelligence |
| `SS-12` | Copy previous month's budget | **Should Have** (new) | Budgeting |

### 4.2 Requirement Candidates (`02_Deliverable_2/D2.md`)

| Candidate ID | Title | Basis and Proposed Behaviour | Priority |
| :--- | :--- | :--- | :--- |
| `DR-03` | Spoken cash capture | Promoted from Should Have. Provide voice cash expense entry through editable speech-to-text transcript and reviewable draft. | **Must Have** |
| `DR-05` | Accounting foundation | Updated baseline. Mandatory balanced double-entry records across expenses, assets, and rare liabilities. Products link to category accounts. | **Must Have** |
| `DR-07` | Product intelligence and ledger | Updated baseline. Purchase-line record, line discounts, net unit price history, and dedicated product ledger view. | **Must Have** |
| `DR-13` | Personal budgeting | Project design decision. Overall and per-category monthly budgets, spent/remaining/percent metrics, warning alerts (80% TODO), exceeded alerts (100% TODO), available-to-spend tracking, and assistant budget queries (Must Have). Copy previous month's budget (Should Have). | **Must Have / Should Have** |
| `DR-14` | Upcoming payment tracking | Project design decision. Record one-off upcoming payments, deduct from available-to-spend, flag past-due items, convert to expense draft upon user payment confirmation. | **Must Have** |

### 4.3 Formal Requirement IDs (`03_Deliverable_3/D3.md`)

#### Functional Requirements (FR)

| ID | Subsystem | Requirement Summary | Priority |
| :--- | :--- | :--- | :--- |
| `FR-CAP-03` | Capture | Voice cash entry: speech-to-text capture into an editable transcript and standard reviewable draft. (Promoted from `FR-OPT-01`). | **Must Have** |
| `FR-CAT-02` | Accounting | Internal Chart of Accounts with stable codes, asset, liability, and expense types. Products link to category accounts. | **Must Have** |
| `FR-CAT-03` | Accounting | Mandatory balanced double-entry journals for every committed transaction (total debits equal total credits) across expenses, assets, and rare liabilities. | **Must Have** |
| `FR-PROD-01` | Product | Multi-tier identity separation: original text, item name, brand, canonical type, category, account. | **Must Have** |
| `FR-PROD-02` | Product | Net unit price history: track recorded prices per unit using net rate after discounts. | **Must Have** |
| `FR-PROD-04` | Product | Purchase-line record and product ledger: store complete purchase line per receipt item and display in a dedicated product ledger view. | **Must Have** |
| `FR-BUD-01` | Budgeting | Monthly overall and category budget management: set, edit, and delete budget limits. | **Must Have** |
| `FR-BUD-02` | Budgeting | Budget consumption tracking: calculate and display spent amount, remaining amount, and percent used. | **Must Have** |
| `FR-BUD-03` | Budgeting | In-app budget alerts: generate warning alerts (proposed at 80% TODO) and exceeded alerts (proposed at 100% TODO). | **Must Have** |
| `FR-BUD-04` | Budgeting | Available to spend: compute dynamic balance as `budget - spent - unpaid upcoming payments`. | **Must Have** |
| `FR-BUD-05` | Budgeting | Budget duplication: copy previous month's budget forward into current month. | **Should Have** |
| `FR-UPAY-01`| Upcoming | Record one-off upcoming payments with name, amount, due date, and category. | **Must Have** |
| `FR-UPAY-02`| Upcoming | Non-expense status: retain upcoming payment as non-expense obligation and deduct from available to spend. | **Must Have** |
| `FR-UPAY-03`| Upcoming | Payment confirmation: convert confirmed upcoming payment into normal expense draft for review and saving. | **Must Have** |
| `FR-UPAY-04`| Upcoming | Past-due handling: visually flag overdue payments without auto-posting or auto-recording. | **Must Have** |
| `FR-AI-02`  | Assistant | Expanded to answer questions regarding budget status, remaining funds, and upcoming payments. | **Must Have** |

#### Traceability Matrix Update (D3 Section 7)

| D2 Candidate | Business Requirements | Functional Requirements |
| :--- | :--- | :--- |
| `DR-01` Receipt capture and review | BR-01, BR-02, BR-06 | FR-OCR-01 to FR-OCR-03; FR-LED-01 |
| `DR-02` Manual and text cash entry | BR-01, BR-02 | FR-CAP-01, FR-CAP-02; FR-LED-01 |
| `DR-03` Voice entry | BR-01, BR-06 | FR-CAP-03 |
| `DR-04` Confirmable local categorisation | BR-02, BR-06 | FR-CAT-01; FR-LED-01 |
| `DR-05` Accounting foundation | BR-02 | FR-CAT-02, FR-CAT-03 |
| `DR-06` Ledger and summaries | BR-02, BR-03 | FR-LED-01, FR-LED-02, FR-LED-04 |
| `DR-07` Product intelligence and ledger | BR-04 | FR-PROD-01 to FR-PROD-04 |
| `DR-08` Specialised assistant | BR-03, BR-04, BR-05, BR-06 | FR-AI-01 to FR-AI-04 |
| `DR-09` Account, privacy and maintenance | BR-02, BR-05, BR-06 | FR-AUTH-01 to FR-AUTH-03; FR-LED-03 |
| `DR-10` Localisation, export and labels | BR-07 | FR-OPT-02 to FR-OPT-04 |
| `DR-11` Visualisations, comparisons and archive | BR-07 | FR-OPT-05 to FR-OPT-07 |
| `DR-12` Additional recording support | BR-08 | FR-OPT-08 to FR-OPT-11 |
| `DR-13` Personal budgeting | BR-03, BR-06, BR-07 | FR-BUD-01 to FR-BUD-04 (Must Have); FR-BUD-05 (Should Have) |
| `DR-14` Upcoming payments | BR-02, BR-03, BR-06 | FR-UPAY-01 to FR-UPAY-04 |

---

## 5. Recounted Requirement Totals

### Comparison of D3 Requirement Counts

| Category | Baseline Count | Adjustments | New Count |
| :--- | :--- | :--- | :--- |
| **Business Requirements (BR)** | 8 | No new BRs needed (covered under expanded BR-01, BR-02, BR-03, BR-07). (6 Must Have, 1 Should Have, 1 Could Have) | **8** |
| **Functional Requirements (FR)** | 33 | +1 Voice (`FR-CAP-03` promoted from `FR-OPT-01`)<br>+1 Product Ledger (`FR-PROD-04`)<br>+4 Budget Must Have (`FR-BUD-01` to `FR-BUD-04`)<br>+1 Budget Should Have (`FR-BUD-05`)<br>+4 Upcoming Payments (`FR-UPAY-01` to `FR-UPAY-04`)<br>-1 Voice removed from Optional (`FR-OPT-01`)<br>**Net change: +9 FRs** | **42** |
| **Non-Functional Requirements (NFR)** | 18 | Requirements clarified for mandatory double-entry and budget consistency; count unchanged. (17 Must Have, 1 Should Have, 0 Could Have) | **18** |
| **Total Requirements** | **59** | **Net change: +9** | **68** |

### Breakdown by Priority Tier (New Totals)

| Priority | Business Requirements | Functional Requirements | Non-Functional Requirements | Total |
| :--- | :--- | :--- | :--- | :--- |
| **Must Have** | 6 | 31 (was 22; +1 voice, +1 prod ledger, +4 budget, +4 upcoming, -1 opt voice) | 17 | **54** |
| **Should Have** | 1 | 7 (was 7; -1 voice, +1 copy budget) | 1 | **9** |
| **Could Have** | 1 | 4 (unchanged) | 0 | **5** |
| **Total** | **8** | **42** | **18** | **68** |

---

## 6. Test Scenarios to Update and Add

### Updated Scenarios in D3 Section 11

1. **Scenario 1 (Mixed receipt):**
   - Update to verify purchase-line records: each line stores product, brand, canonical type, quantity, unit, unit price, discount, net rate, line total, category, and account. Verify both lines link to category accounts.
2. **Scenario 3 (Receipt discount and adjustment):**
   - Update: discount of Rs. 10 is recorded on the specific purchase line. Net unit price is updated. Price history verifies that the net unit price is tracked. Allocations reconcile with zero difference.
3. **Scenario 4 (Double-entry balance):**
   - Update from conditional ("if double-entry is selected") to mandatory: every saved cash grocery purchase of Rs. 2,500 generates balanced debit to Groceries Expense and credit to Cash Asset. Reject any journal where debits do not equal credits. Test liability scenario (Rs. 1,000 unpaid utility bill credits Utility Payable liability).

### New Dedicated Test Scenarios to Add

9. **Scenario 9 (Voice Cash Entry):**
   - Speak "Rickshaw 350 rupees". Verify speech-to-text generates an editable draft with Rs. 350 and Transport category. Confirm and save. Verify the record is saved to the ledger with balanced journal entry.
10. **Scenario 10 (Budget Alerts and Available to Spend):**
    - Set monthly Food budget of Rs. 10,000. Log Rs. 8,200 spending. Verify warning alert triggers (at 80% TODO). Log Rs. 1,000 upcoming grocery bill. Verify `Available to spend = 10,000 - 8,200 - 1,000 = Rs. 800`. Log Rs. 1,000 expense; verify exceeded alert triggers (over 100% TODO).
11. **Scenario 11 (Upcoming Payment Lifecycle):**
    - Record upcoming payment "Electricity Bill" Rs. 4,500 due 5 days ahead. Verify it does not appear in current month expense totals or ledger history. Advance date past due; verify past-due visual flag appears without creating an expense. Confirm payment; verify conversion to expense draft, user review, saving, and debit to Utilities Expense and credit to Cash.
12. **Scenario 12 (Product Ledger and Net Rate):**
    - Inspect product ledger for "Bonus 1kg". Verify line displays original text, brand, merchant, date, quantity 1, unit kg, price Rs. 350, discount Rs. 50, net rate Rs. 300, line total Rs. 300. Verify price history reflects Rs. 300/kg.

---

## 7. Feasibility Risk Note for Four-Student Team

### Risk Statement
Adding full double-entry accounting, purchase-line ledgers, personal budgeting, and upcoming payment tracking increases data-modelling and interface complexity. For a four-student undergraduate team with fixed FYP deadlines, there is a risk of delivery delays if the accounting engine or budget calculations require custom configuration screens.

### Feasibility Fix and Mitigation Strategy
1. **Fixed Default Chart of Accounts:**
   - Pre-configure an immutable, standard Chart of Accounts behind the interface with predefined asset accounts (Cash, Bank), liability accounts (Unpaid Bills, Short-term Payable), and expense accounts mapped 1:1 to standard user categories (Ration, Transport, Utilities, Healthcare).
   - Ordinary users never configure accounts, codes, or journal templates.
2. **Deterministic Double-Entry Posting Templates:**
   - Hard-code automated posting templates behind standard user actions:
     - Cash expense: Debit `[Category Expense]`, Credit `[Cash Asset]`.
     - Confirmed bill payment: Debit `[Category Expense]`, Credit `[Cash Asset]`.
     - Unpaid bill (rare liability): Debit `[Category Expense]`, Credit `[Bills Payable Liability]`.
   - This eliminates dynamic journal configuration while maintaining strict double-entry balance.
3. **Managed Service Integration for Voice:**
   - Use standard device-native speech-to-text (Android SpeechRecognizer API) or managed cloud speech APIs. The team will not train a custom speech recognition model.
4. **Calculated Read-Only Budget Views:**
   - Compute budget consumption (`spent`, `remaining`, `percent`, `available to spend`) dynamically via lightweight SQL/database aggregation queries rather than building complex background scheduling services.
5. **Clear Scope Fence:**
   - Maintain strict exclusion of business accounting modules (no invoice generation, no inventory tracking, no POS, no depreciation, no payroll, no tax filing).
