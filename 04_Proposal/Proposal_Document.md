# DailyKhata Project Proposal

## 1. Overview

DailyKhata is a personal expense management application designed for Pakistani smartphone users who handle cash and paper receipts.
The mobile-first application combines receipt scanning, manual cash entry, voice entry, balanced double-entry accounting records, purchase-line tracking, monthly budgets and an AI Financial Assistant.
It helps users record daily spending with minimal manual typing and review their financial history with confidence.
The system serves personal and household recording needs without connecting to bank accounts or executing financial payments.
This project is an undergraduate Final Year Project developed by a four-student Computer Science team at Beaconhouse National University.

---

## 2. Problem Statement

### 2.1 Statement
Paper receipts and unrecorded cash purchases leave personal and household expense histories scattered, incomplete and hard to understand.
Manual transcription takes too much effort, so users frequently abandon expense tracking after a few weeks.
Users need low-effort capture routes, trustworthy categories and clear ways to review their spending history.

### 2.2 User Pain Points
- **Scattered records:** Receipts fade or get lost. Notes in diaries or phone applications stay separate and require manual calculations at month-end.
- **Unrecorded cash spending:** Small cash expenses like public transport fares or street purchases lack receipts and are forgotten or recorded with inaccurate amounts.
- **Burden of manual typing:** Entering store names, dates, item names and amounts by hand takes too much time and causes users to stop tracking.
- **Mixed receipt classification:** Receipts from grocery stores contain multiple product types. Generic applications assign only one category to the entire bill, hiding actual spending patterns.
- **Lack of item price history:** Existing tools record only category totals. They do not track how the price of a specific staple product has changed across purchases and pack sizes.
- **Budget blind spots:** Users often do not know how much money remains available to spend before committing to new purchases during the month.

### 2.3 Scope Boundaries
- **Single-account boundary:** One account holder manages their records. Family members review summaries shared by the account holder. Shared logins, multi-user accounts and household invitations are excluded (see Section 3.4).
- **Personal expense boundary:** Small shopkeepers can use the application strictly for shop petty cash and supplier expenses. Business accounting features such as point-of-sale terminals, customer credit ledgers (udhaar), inventory stock tracking and sales recording are excluded (see Section 3.4).
- **Read-only boundary:** The AI assistant answers questions using stored user data only. It cannot execute bank payments or transfer funds (see Section 3.4).

---

## 3. Product Vision and Scope

### 3.1 Product Vision
DailyKhata gives Pakistani consumers an easy, dependable mobile ledger that captures paper and cash spending quickly and turns raw purchases into structured financial records.
Behind simple everyday category labels, the system maintains balanced double-entry accounting records, item-level product history, category budgets and conversational answers grounded in real data.
It reduces data-entry friction while providing clear visibility into household spending trends and price inflation.

### 3.2 Solution Architecture Idea
1. **Multi-modal capture:** Users record purchases by photographing printed paper receipts, typing short notes or speaking cash descriptions aloud.
2. **Mandatory human review:** Optical character recognition (OCR) and text parsing propose structured fields, but users always confirm or correct values before saving.
3. **Structured data foundation:** Confirmed receipts decompose into individual purchase-line records with discounts and net unit prices, linked to an internal Chart of Accounts.
4. **Balanced accounting engine:** Every transaction posts automatically to balanced double-entry accounts across expenses, cash assets and rare liabilities, without showing technical accounting jargon to the user.
5. **Proactive budget tracking:** Monthly overall and category budgets track spent totals, remaining balances and available spending capacity after unpaid upcoming payments.
6. **Read-only AI Financial Assistant:** A specialised assistant answers natural-language spending questions, tracks product prices and explains budget status using stored user records.

### 3.3 Scope Baseline Register

| Priority | Feature / Capability | Description |
| :--- | :--- | :--- |
| **Must Have** | User registration and session control | Secure account creation, password hashing and account-isolated data access. |
| **Must Have** | Basic profile and summary settings | Manage display name and default monthly summary preference. |
| **Must Have** | Personal digital expense ledger | Core storage and chronological listing of recorded expense transactions. |
| **Must Have** | Receipt photograph and image upload | Camera capture or file upload of printed paper receipts. |
| **Must Have** | Receipt OCR processing | Text recognition on legible printed receipts. |
| **Must Have** | Structured receipt extraction | Automatic extraction of store name, date, line items, quantities, prices, discounts and total. |
| **Must Have** | Mandatory user review and correction | Mandatory confirmation screen to inspect and correct extracted data before saving. |
| **Must Have** | Manual quick expense entry | Short form for expenses without receipts. |
| **Must Have** | Text-based cash expense entry | Quick natural-language text parsing for cash purchases. |
| **Must Have** | Voice-based cash expense entry | Spoken cash entry converted to an editable transcript and standard review draft. |
| **Must Have** | Automatic expense categorisation | Category suggestions for whole transactions and individual line items. |
| **Must Have** | Category confirmation and correction | User approval or correction of proposed categories before saving. |
| **Must Have** | Culturally familiar category labels | Predefined local English labels (such as Ration, Transport, Utilities). |
| **Must Have** | Full internal Chart of Accounts | Structured internal accounts (assets, liabilities, expenses) behind friendly categories. |
| **Must Have** | Category-to-account mapping | Stable mapping from user categories to internal expense accounts. |
| **Must Have** | Balanced double-entry foundation | Unconditional double-entry storage where total debits equal total credits. |
| **Must Have** | Purchase-line records | Individual storage for each receipt item with product, brand, type, rate, discount and net price. |
| **Must Have** | Dedicated product ledger | View showing item purchases and price trends across time. |
| **Must Have** | Item-level price history | Historical tracking of unit prices using net price after discounts. |
| **Must Have** | Semantic product classification | Grouping related items under generic product types without erasing brand identities. |
| **Must Have** | Transaction history, search and filters | Search by store, category, item text, price or date range. |
| **Must Have** | Category totals and monthly summaries | Aggregated monthly spending totals and counts without double counting. |
| **Must Have** | Visual dashboard | Overview of current month spending, category totals and recent transactions. |
| **Must Have** | Monthly personal budgeting | Set, edit and delete overall and category budgets with spent, remaining and percent metrics. |
| **Must Have** | In-app budget alerts | Warning alerts at 80% (TODO) and exceeded alerts at 100% (TODO). |
| **Must Have** | Available-to-spend tracking | Dynamic calculation: `budget - spent - unpaid upcoming payments`. |
| **Must Have** | One-off upcoming payments | Track scheduled payments with due dates; flag past-due items; convert to expense drafts upon payment. |
| **Must Have** | Natural-language query processing | Plain-language spending lookups and summary questions. |
| **Must Have** | Grounded AI Financial Assistant | Read-only conversational answers on spending, price history and budget status. |
| **Must Have** | Edit and delete maintenance | Edit and delete saved transactions with consistent updates to summaries and budgets. |
| **Must Have** | Standard Android device support | Usable interface on standard Android-class devices. |
| **Should Have** | English and Urdu localisation | Bilingual interface, Urdu RTL layout and Urdu assistant querying. |
| **Should Have** | CSV and/or PDF export | Export of recorded transactions and spending tables. |
| **Should Have** | Copy previous month's budget | Duplicate previous month's budget allocations into current month. |
| **Should Have** | Custom labels for existing categories | User renaming of predefined category labels. |
| **Should Have** | Simple spending visualisations | Visual charts and distribution graphs. |
| **Should Have** | Dedicated month comparison view | Screen comparing spending across two selected billing months. |
| **Should Have** | Receipt image archive | Retain and view uploaded receipt photos after extraction. |
| **Could Have** | User-created categories | Define brand-new categories with custom account mappings. |
| **Could Have** | Offline draft expense entry | Local queuing of cash expense drafts when network is unavailable. |
| **Could Have** | Expense reminders | Local notifications prompting regular expense logging. |
| **Could Have** | Exportable household summary | Pre-formatted spending summary designed for family review. |

### 3.4 Out of Scope
The following capabilities are excluded from the project:
- **Banking integrations:** Direct bank account linking, automated credit/debit card synchronisation, Easypaisa/JazzCash API integration and open banking APIs.
- **Money movement:** Payment gateway processing, sending or receiving money, money transfers and bill payment execution.
- **Business enterprise modules:** Point-of-sale (POS) systems, retail sales ledgers, customer credit books (udhaar), inventory management, employee payroll, enterprise ERP and corporate multi-tenant management.
- **Statutory compliance:** Statutory tax filing, corporate tax accounting, IFRS compliance certification and external regulatory audits.
- **Financial advisory:** Investment portfolio management, credit scoring, stock trading and commercial financial advice.
- **Production scale:** Infrastructure for millions of concurrent users and banking-grade security certifications (PCI DSS, ISO 27001).

### 3.5 Future Scope
The following enhancements represent potential long-term additions outside the undergraduate project commitment:
- Automated bank and digital wallet transaction syncing.
- Multi-user shared household accounts with invitations and collaborative budgeting.
- Retail store integrations and digital e-receipt ingestion.
- Automated payment execution and recurring scheduled bank pulls.
- Predictive machine-learning anomaly detection and spending forecasts.
- Multi-currency transaction support and regional language expansions.

---

## 4. Functional Requirements

### 4.1 Business Requirements Overview

| ID | Business Requirement | Priority |
| :--- | :--- | :--- |
| **BR-01** | Enable users to record expenses with less repetitive manual typing using receipts, text or voice. | Must Have |
| **BR-02** | Provide trustworthy, correctable records with balanced double-entry accounts and purchase-line tracking. | Must Have |
| **BR-03** | Help account holders understand spending, track budgets, monitor upcoming payments and identify savings. | Must Have |
| **BR-04** | Support item-level product price comparisons over time while preserving brand and pack size differences. | Must Have |
| **BR-05** | Protect user financial privacy through authenticated, account-isolated data access. | Must Have |
| **BR-06** | Deliver responsive workflows on ordinary Android devices with transparent service failure recovery. | Must Have |
| **BR-07** | Improve presentation and sharing through optional localisation, visual charts, budget copying and exports. | Should Have |
| **BR-08** | Support flexible recording habits through optional custom categories, offline drafts and reminders. | Could Have |

### 4.2 Non-Functional Requirements Overview

| ID | Quality Area | Requirement and Acceptance Standard | Priority |
| :--- | :--- | :--- | :--- |
| **NFR-01** | Responsiveness | Acknowledge user input within 1 second; display search and dashboard views within 3 seconds. | Must Have |
| **NFR-02** | Service Feedback | Show processing indicator within 1 second for OCR and AI requests; time out gracefully by 60 seconds. | Must Have |
| **NFR-03** | Credential Security | Store passwords using salted adaptive hashing; support 12 to 64 character passwords; throttle after 5 failed logins. | Must Have |
| **NFR-04** | Transport Security | Encrypt remote communication using TLS; exclude sensitive financial text and session tokens from logs. | Must Have |
| **NFR-05** | Account Isolation | Enforce strict account boundaries; reject all cross-account read, edit, delete, export or assistant requests. | Must Have |
| **NFR-06** | File Upload Safety | Restrict receipt uploads to valid JPEG and PNG files under 10 MiB; reject invalid or disguised files. | Must Have |
| **NFR-07** | Privacy Handling | Transmit only required data subsets to external AI and OCR services; inform users of processing terms. | Must Have |
| **NFR-08** | Data Deletion | Erase deleted expenses from live query results immediately; remove associated images within 24 hours. | Must Have |
| **NFR-09** | Usability Target | Enable 4 out of 5 representative trial users to complete entry, review and search without intervention. | Must Have |
| **NFR-10** | Fault Resilience | Maintain access to saved records when external OCR or AI services fail; provide clear retry options. | Must Have |
| **NFR-11** | Transaction Safety | Ensure expense saving is atomic (either one complete record is saved or none); prevent duplicate entries on retry. | Must Have |
| **NFR-12** | Accounting Precision | Store amounts exactly to 2 decimal places in PKR; enforce balanced double-entry journals for all records. | Must Have |
| **NFR-13** | View Consistency | Update fresh ledger, summary, budget balance and product views immediately following confirmed changes. | Must Have |
| **NFR-14** | Assistant Truthfulness | Produce correct numerical answers in controlled tests; decline unsupported queries without hallucination. | Must Have |
| **NFR-15** | OCR Accuracy | Correctly extract at least 85% of legible receipt totals and 70% of line items in a 20-receipt test set. | Must Have |
| **NFR-16** | Device Compatibility | Operate without horizontal scrolling on Android 11+ devices with 4 GB RAM and 360 CSS-pixel viewports. | Must Have |
| **NFR-17** | Urdu Quality | Pass bilingual review for all translated strings, assistant interactions and right-to-left layout alignment. | Should Have |
| **NFR-18** | Modularity | Maintain modular interfaces with test doubles for OCR, database and language-model integrations. | Must Have |

### 4.3 Detailed Functional Requirements

#### Subsystem 1: Authentication and Profile
- **FR-AUTH-01 (Must Have):** The system shall register a user account with valid credentials, establish an authenticated session upon login, and terminate access upon logout.
  - *Verification Check:* Register a new account, log in, verify session token creation, log out, and confirm subsequent requests are denied.
- **FR-AUTH-02 (Must Have):** The system shall authorise all data operations against the authenticated account, rejecting unauthenticated or cross-account requests without exposing records.
  - *Verification Check:* Attempt to access Account A records using an Account B session; confirm the server returns an HTTP 403 Forbidden response.
- **FR-AUTH-03 (Must Have):** The system shall allow the user to view and update their display name and set a default summary month without changing account ownership.
  - *Verification Check:* Update profile display name and default month; restart application session; confirm updated values persist.

#### Subsystem 2: Expense Capture
- **FR-CAP-01 (Must Have):** The system shall create a reviewable manual expense draft from user input containing an amount, expense date and short description, supporting past dates.
  - *Verification Check:* Enter an expense with yesterday's date; verify the draft displays yesterday's date and correct PKR amount.
- **FR-CAP-02 (Must Have):** The system shall parse short text-based cash expense descriptions into proposed transaction fields and present them for user review and correction.
  - *Verification Check:* Type "Rickshaw 350 rupees"; verify the draft proposes Rs. 350 and Transport category for review.
- **FR-CAP-03 (Must Have):** The system shall accept user-initiated spoken cash expense descriptions, convert audio to an editable text transcript, and parse them into a standard reviewable draft.
  - *Verification Check:* Speak "Milk 280 rupees"; verify the transcript displays correctly and opens a draft with Rs. 280 and Ration category.

#### Subsystem 3: Receipt OCR and Extraction
- **FR-OCR-01 (Must Have):** The system shall accept camera photos and image uploads of paper receipts, process them with OCR, preserve the raw extracted text, and show visual processing state.
  - *Verification Check:* Upload a valid printed receipt image; confirm processing spinner appears; confirm raw text is saved separately.
- **FR-OCR-02 (Must Have):** The system shall extract structured receipt data including store name, date, purchase line items, quantities, unit prices, discounts, line totals and payable total.
  - *Verification Check:* Process a receipt with 3 items; verify each line item includes quantity, unit price, discount, line total and receipt payable total.
- **FR-OCR-03 (Must Have):** The system shall display extracted receipt data for mandatory user review, allow editing of all fields, and permit discarding the draft before confirmation.
  - *Verification Check:* Edit an OCR-extracted store name and line amount; confirm changes save correctly; verify discarded drafts save nothing.

#### Subsystem 4: Categorisation and Accounting Foundation
- **FR-CAT-01 (Must Have):** The system shall suggest categories for transactions and line items, display culturally familiar labels, and record user confirmations or corrections.
  - *Verification Check:* Confirm an item proposed as "Ration"; change another item from "Transport" to "Utilities"; verify saved record reflects user edits.
- **FR-CAT-02 (Must Have):** The system shall maintain an internal Chart of Accounts (assets, liabilities, expenses) and map every confirmed category to a valid internal category account.
  - *Verification Check:* Verify category "Ration" maps internally to "Groceries Expense" account code in database.
- **FR-CAT-03 (Must Have):** The system shall store every confirmed transaction in a balanced double-entry structure where total debits equal total credits across expenses, assets and rare liabilities.
  - *Verification Check:* Save a cash expense of Rs. 2,500; inspect database journal entries; confirm Debit Groceries Expense Rs. 2,500 equals Credit Cash Rs. 2,500.

#### Subsystem 5: Product Intelligence and Purchase Lines
- **FR-PROD-01 (Must Have):** The system shall keep raw receipt text, item name, brand, canonical product type, category and accounting classification distinct without merging different items.
  - *Verification Check:* Add "Surf Excel 1kg" and "Bonus 1kg"; confirm both share canonical type "Laundry Detergent" but keep separate brand records.
- **FR-PROD-02 (Must Have):** The system shall display recorded product prices with dates and quantities, tracking historical price trends using the net unit price after line discounts.
  - *Verification Check:* Record an item with price Rs. 200 and discount Rs. 20; verify price history charts record net rate of Rs. 180.
- **FR-PROD-03 (Must Have):** The system shall compare related product prices using equivalent units (such as price per kilogram) where pack sizes are known, stating limitations when sizes are missing.
  - *Verification Check:* Compare 500g detergent at Rs. 350 with 1kg detergent at Rs. 600; confirm system displays Rs. 700/kg versus Rs. 600/kg.
- **FR-PROD-04 (Must Have):** The system shall store each receipt item as an individual purchase-line record and provide a dedicated product ledger view showing purchases over time.
  - *Verification Check:* Open product ledger; search for "Milk"; confirm historical table displays store name, date, quantity, unit price, discount and net rate.

#### Subsystem 6: Ledger, Search and Summaries
- **FR-LED-01 (Must Have):** The system shall save complete expense records only after user confirmation, displaying them in chronological order by expense date.
  - *Verification Check:* Save an expense; confirm it appears in transaction history sorted by purchase date rather than entry timestamp.
- **FR-LED-02 (Must Have):** The system shall search and filter transactions by combined date range, category, store name, item text and price thresholds.
  - *Verification Check:* Filter history by category "Transport" and date range of last month; confirm matching entries appear with non-matching items excluded.
- **FR-LED-03 (Must Have):** The system shall support editing and deleting saved expenses, updating dependent accounting records, category totals and summaries consistently.
  - *Verification Check:* Delete a saved Rs. 500 expense; verify monthly total and category total decrease by exactly Rs. 500 immediately.
- **FR-LED-04 (Must Have):** The system shall compute category totals and monthly spending summaries, and present a dashboard showing monthly spending and recent entries.
  - *Verification Check:* Review dashboard; confirm displayed monthly total equals the sum of individual confirmed transactions for that calendar month.

#### Subsystem 7: AI Financial Assistant
- **FR-AI-01 (Must Have):** The assistant shall process natural-language spending questions, maintain context for follow-up questions, and access only the user's authorised records.
  - *Verification Check:* Ask "How much did I spend on groceries this month?"; ask follow-up "What about last week?"; verify correct context-aware responses.
- **FR-AI-02 (Must Have):** The assistant shall answer transaction queries, category breakdowns, period comparisons, past recurring patterns, budget balances and upcoming obligations.
  - *Verification Check:* Ask "What is remaining in my food budget?"; confirm assistant reports correct remaining balance and upcoming obligations.
- **FR-AI-03 (Must Have):** The assistant shall support semantic product price comparisons and personalised saving suggestions based strictly on recorded history.
  - *Verification Check:* Ask "Did I pay more for cooking oil in August or September?"; confirm assistant compares recorded net unit prices accurately.
- **FR-AI-04 (Must Have):** The assistant shall distinguish recorded facts from suggestions, state data limitations, remain read-only, and decline investment or banking requests.
  - *Verification Check:* Ask "Which stock should I buy?"; confirm assistant politely declines and explains it only analyses personal recorded expenses.

#### Subsystem 8: Personal Budgeting
- **FR-BUD-01 (Must Have):** The system shall allow the user to set, edit and delete overall monthly spending budgets and category-specific monthly spending budgets.
  - *Verification Check:* Set a monthly Ration budget of Rs. 20,000; edit it to Rs. 25,000; delete it; confirm budget records update accurately.
- **FR-BUD-02 (Must Have):** The system shall calculate and display the spent amount, remaining balance and percentage used for each active budget in the selected month.
  - *Verification Check:* Set budget of Rs. 10,000; record Rs. 4,000 in spending; confirm display shows Rs. 4,000 spent (40%) and Rs. 6,000 remaining.
- **FR-BUD-03 (Must Have):** The system shall display in-app warning alerts at 80% spending (TODO) and exceeded alerts at 100% spending (TODO).
  - *Verification Check:* Log expenses reaching Rs. 8,200 on a Rs. 10,000 budget; verify warning alert appears; log additional Rs. 2,000; verify exceeded alert appears.
- **FR-BUD-04 (Must Have):** The system shall compute and display available to spend using the formula: `budget - spent - unpaid upcoming payments`.
  - *Verification Check:* On a Rs. 10,000 budget with Rs. 6,000 spent and Rs. 1,500 unpaid upcoming bills, confirm available to spend shows Rs. 2,500.
- **FR-BUD-05 (Should Have):** The system shall allow the user to copy previous month's budget targets into the current month.
  - *Verification Check:* Click "Copy Last Month's Budget"; verify all category limits from previous month populate the current month.

#### Subsystem 9: Upcoming Payments
- **FR-UPAY-01 (Must Have):** The system shall allow the user to create, view, edit and delete one-off upcoming payment records with name, amount, due date and category.
  - *Verification Check:* Create upcoming payment "Electricity Bill" Rs. 5,000 due in 10 days; confirm record appears in upcoming payments list.
- **FR-UPAY-02 (Must Have):** The system shall treat upcoming payments as non-expense obligations while unpaid, excluding them from recorded expense history.
  - *Verification Check:* Confirm the Rs. 5,000 upcoming bill does not appear in ledger history and does not increase current monthly spent total.
- **FR-UPAY-03 (Must Have):** The system shall convert an upcoming payment into a standard expense draft for review and saving upon explicit user payment confirmation.
  - *Verification Check:* Click "Mark as Paid" on upcoming bill; verify an expense review draft opens with pre-filled details; confirm saving creates balanced journal.
- **FR-UPAY-04 (Must Have):** The system shall visually flag upcoming payments whose due date is past, and shall never automatically post past-due items as expenses.
  - *Verification Check:* Advance system date past the due date; verify overdue warning icon appears; confirm ledger remains unchanged.

#### Subsystem 10: Optional Features
- **FR-OPT-02 (Should Have):** The system shall provide English and Urdu interface selection, right-to-left layout alignment, and Urdu assistant query support.
  - *Verification Check:* Switch language to Urdu; verify UI labels, numbers and layouts display in proper RTL format.
- **FR-OPT-03 (Should Have):** The system shall export selected transactions in CSV or PDF format, sanitising special characters to prevent formula injection.
  - *Verification Check:* Export monthly expenses to CSV; verify all transaction dates, categories and amounts match ledger records.
- **FR-OPT-04 (Should Have):** The system shall allow custom display labels for existing categories without changing internal account mappings.
  - *Verification Check:* Rename "Ration" display label to "Groceries"; verify internal account mapping to Groceries Expense remains intact.
- **FR-OPT-05 (Should Have):** The system shall generate visual charts of spending distributions agreeing with recorded category totals.
  - *Verification Check:* Inspect monthly category pie chart; confirm slice percentages match calculated category totals.
- **FR-OPT-06 (Should Have):** The system shall provide dedicated month-to-month comparison screens showing absolute spending differences.
  - *Verification Check:* Select July and August; verify comparison view displays difference in category spending and handles zero-spend categories.
- **FR-OPT-07 (Should Have):** The system shall archive and retrieve uploaded receipt photos linked to saved transactions under account access controls.
  - *Verification Check:* Open saved grocery expense; click "View Receipt"; verify original uploaded image displays.
- **FR-OPT-08 (Could Have):** The system shall allow users to create personal expense categories mapped to valid existing expense accounts.
  - *Verification Check:* Create new category "Books"; map to Miscellaneous Expense; log transaction; verify account mapping.
- **FR-OPT-09 (Could Have):** The system shall store expense drafts locally when offline and synchronize them for review when network connectivity returns.
  - *Verification Check:* Disable network; enter cash expense draft; reconnect network; confirm draft is available for review and saving.
- **FR-OPT-10 (Could Have):** The system shall allow users to schedule local device reminders prompting regular expense logging.
  - *Verification Check:* Enable daily reminder at 9:00 PM; verify local notification triggers at scheduled time.
- **FR-OPT-11 (Could Have):** The system shall generate pre-formatted expense summary exports designed for household review without creating shared logins.
  - *Verification Check:* Generate household summary export; confirm clear layout showing category breakdowns suitable for family discussion.

---

## 5. Requirement Elicitation

### 5.1 Elicitation Techniques and Justification
The engineering team employed four complementary elicitation techniques:
1. **Interviews and Surveys:** Explored why users abandon current tracking methods, how often they update records, and which capture formats they prefer.
2. **Informal Observation:** Examined real-world behavior at the point of purchase across homes, student rooms, university canteens and neighbourhood shops to see when entries are delayed or forgotten.
3. **Existing System Analysis:** Evaluated competing applications on Android to understand user friction, category limitations and missing product-history features.
4. **Document Analysis and Engineering Design:** Defined architectural foundations (Chart of Accounts, balanced double-entry rules, purchase-line schemas, budgeting rules and AI grounding) to ensure system consistency.

### 5.2 Fieldwork Summary (22 Interviews and Surveys)
The elicitation gathered findings from 22 interviews and surveys.
Participants reported that typing every field by hand caused them to stop recording expenses after two to three weeks.
They expressed strong interest in photographing receipts and speaking cash purchases, provided they could check and correct suggested numbers before saving.
Three participant statements illustrate these core themes:
> Ayesha Tariq: "If I could just take a picture and it sorts itself out, I would actually keep doing it. Typing it all in is why I stop after two weeks."
> 
> Hamza Sheikh: "I deleted the last app I tried because filling in every field felt like an assignment, not something I would do on my own."
> 
> Usman Raza: "Even if I could just say the amount out loud when a customer pays, that alone would stop me from losing track."

### 5.3 Observation Findings
Observation showed that small cash transactions are rarely recorded immediately.
People delay logging until evening or weekend, leading to forgotten purchases, rounded numbers and missing details.
In addition, users taking notes on paper or in phone apps had to do repetitive mental arithmetic to find out how much money they had spent.
This directly justifies retrospective expense dating, quick editing and automatic monthly summaries.

### 5.4 Existing System Analysis
Exploratory review of existing tools revealed three major gaps:
1. Heavy manual form entry with few automated capture alternatives.
2. Rigid international category structures lacking local context (such as Ration).
3. Complete absence of item-level price history tracking across repeated shopping trips.

### 5.5 Key Elicitation Findings

| Evidence Basis | Core Finding | System Implication |
| :--- | :--- | :--- |
| Interview statements (Ayesha, Hamza) | Manual typing and long forms cause tracking fatigue. | Receipt scanning, quick manual entry and text entry. |
| Interview statement (Usman) | Hands-free spoken logging prevents losing track of cash. | Voice cash entry as a core Must Have capture route. |
| User survey questions | Users distrust fully automatic categorization. | Mandatory review and confirmation screen before saving. |
| Field observation | Purchases are frequently recorded hours or days later. | Retrospective dates, editable records and monthly aggregation. |
| Existing app testing | Existing apps lack staple price tracking and local labels. | Local category labels, product ledger and net price history. |
| Engineering design decisions | Financial queries require rigorous backend data integrity. | Balanced double-entry accounts, monthly budgets and read-only AI. |

### 5.6 Stakeholder Matrix

| Stakeholder Group | Primary Interest | System Impact |
| :--- | :--- | :--- |
| **Primary Account Holders** (Homemakers, students, salaried staff) | Fast capture, trustworthy records, clear spending review. | Direct influence on core capture workflows and review screens. |
| **Small Shopkeepers** (Secondary direct users) | Simple petty cash and supplier expense records. | Reuses personal expense workflow; excludes retail sales and POS. |
| **Family Members** (Secondary beneficiaries) | Understandable household spending totals shared by user. | Informs summary readability; no separate account logins created. |
| **Development Team** (4 students) | Feasible implementation within academic schedule constraints. | Drives modular architecture and managed service integration. |
| **Academic Supervisor & Evaluators** | Defensible methodology, verified scope and academic rigor. | Evaluates evidence tracing and engineering documentation. |
| **Technical Service Providers** (OCR, AI, Cloud) | Reliable APIs, data privacy compliance and cost limits. | Determines latency, cost feasibility and offline boundaries. |

---

## 6. Target Market and Feasibility

### 6.1 Target Market Groups
DailyKhata focuses on three primary demographic segments in Pakistan:
1. **Homemakers and Household Managers (P-01):** Manage weekly grocery budgets, handle printed store receipts and cash, and need to track staple price changes over time.
2. **Salaried Professionals (P-02):** Reconcile personal expenses monthly, handle utility bills, and require plain-language answers to review spending patterns.
3. **University Students (P-03):** Handle limited monthly allowances and frequent small cash purchases, needing rapid no-receipt entry without complex forms.

Small shopkeepers (P-05) form a secondary user group using the same ledger strictly for petty cash and supplier receipts. Family members (P-04) act as secondary beneficiaries reviewing summaries exported or shared by the primary user.

### 6.2 Five Canonical Personas

| Persona | Demographics and Role | Goals and Expectations |
| :--- | :--- | :--- |
| **P-01: Ayesha Tariq** | 34; Homemaker & household manager; Primary user | Handles supermarket receipts and vegetable vendor cash. Wants weekly visibility and grocery price tracking. Prefers receipt scanning to manual typing. |
| **P-02: Bilal Ahmed** | 27; Salaried IT professional; Primary user | Tracks monthly living expenses and utility bills. Wants searchable records, monthly budget tracking and plain-language answers with minimal effort. |
| **P-03: Hamza Sheikh** | 21; University student; Primary user | Manages monthly allowance and canteen cash spending. Wants fast text or voice logging without filling out complex forms. |
| **P-04: Zubair Hassan** | Age unrecorded; Family spouse; Secondary beneficiary | Reviews monthly household totals with the primary account holder. Needs clear, jargon-free summary exports without needing a separate login. |
| **P-05: Usman Raza** | 41; Neighbourhood shopkeeper; Secondary direct user | Tracks shop petty cash and wholesale supplier receipts. Uses expense capture only; does not need sales or customer credit features. |

### 6.3 Competitor Analysis and Feature Matrix

The team evaluated five competing mobile applications based on verified public listings on 4 October 2026:
- **Smart Expense Manager:** Pakistani offline tracker with PKR, Urdu and basic receipt scanning.
- **Cortix SL:** Pakistani AI expense tracker with OCR, voice commands, monthly budgets and exports.
- **Raqam:** AI-first expense tracker with chat entry, line-item extraction and multi-currency support.
- **Price Diary:** Grocery price comparison app with AI receipt scanning, voice input and item price trends.
- **Spendee:** International budget tracker with AI receipt scanning, category budgets and bank account syncing.

The table below evaluates these competitors across features where DailyKhata is **Yes** and **Must Have**. "No" indicates the capability is not documented in the public listing.

| Feature (DailyKhata Must Have) | DailyKhata (Proposed) | Smart Expense Manager | Cortix SL | Raqam | Price Diary | Spendee |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Pakistani Rupee (PKR) primary focus | **Yes** | Yes | Yes | Yes | No* | Yes |
| Voice cash expense entry | **Yes** | No* | Yes | No* | Yes | No* |
| Receipt image capture and OCR | **Yes** | Yes | Yes | Yes | Yes | Yes |
| Purchase line items extracted from receipt | **Yes** | No* | No* | Yes | Yes | No* |
| Text entry without receipt | **Yes** | Yes | Yes | Yes | Yes | Yes |
| Mandatory user review screen before saving | **Yes** | Yes | Yes | Yes | Yes | Yes |
| Culturally familiar local labels (e.g. Ration) | **Yes** | Yes | No* | No* | No* | No* |
| Item-level product price history over time | **Yes** | No* | No* | No* | Yes | No* |
| Equivalent-unit price comparison across brands | **Yes** | No* | No* | No* | No* | No* |
| Conversational AI assistant on own records | **Yes** | No* | No* | Yes | No* | No* |
| Monthly overall and per-category budgets | **Yes** | No* | Yes | Yes | No* | Yes |
| Upcoming payments tracking with past-due flags | **Yes** | No* | No* | No* | No* | Yes |
| Proper double-entry records behind categories | **Yes** | No* | No* | No* | No* | No* |

*\* Marked "No" because the feature is not documented in the public listing.*

### 6.4 Value Proposition and User Adoption
Existing applications treat saved receipts as static totals with generic tags.
DailyKhata's key value is what happens **after** an expense is saved:
1. The transaction decomposes into individual purchase-line records in a product ledger.
2. Net unit prices (after line discounts) update staple price histories and unit comparisons.
3. The transaction posts automatically to balanced double-entry accounts without technical complexity.
4. Category budgets update spent totals and recompute available spending capacity.
5. The read-only AI Financial Assistant provides factual answers grounded in stored user data.

By addressing the main cause of abandonment (typing fatigue) through receipt OCR, quick text and voice entry, DailyKhata lowers entry barriers while delivering actionable financial insights.

### 6.5 Implementation Feasibility

#### Student Team Capacity
The project is built by four BS Computer Science students over two semesters.
Work is divided across user interface engineering, backend API services, accounting logic, OCR integration and conversational AI integration.

#### Tools and Technologies
- **Client Application:** Mobile-first architecture targeting ordinary Android-class devices (Flutter or React Native).
- **Backend API:** Lightweight REST API services (Python FastAPI or Node.js) managing authentication, data processing and session tokens.
- **Database:** Relational storage (PostgreSQL or SQLite) enforcing foreign-key integrity, ACID transactions and balanced double-entry ledger constraints.
- **Cloud Infrastructure:** Standard containerised hosting or serverless functions with TLS encryption and automated backups.

#### External OCR and AI Services
- **OCR Engine:** Integration with established vision APIs (such as Google Cloud Vision API or Tesseract OCR) rather than training custom models from scratch.
- **AI Financial Assistant:** Grounded retrieval using pre-trained language model APIs (such as Google Gemini API), operating in read-only mode over authenticated user records.

#### Project Risks and Feasibility Mitigations

| Identified Risk | Potential Impact | Practical Mitigation Strategy |
| :--- | :--- | :--- |
| **Double-entry complexity** | Modeling full accounting could cause development delays for students. | Use a fixed default Chart of Accounts and automated posting templates. Users never configure accounting codes or journals. |
| **OCR extraction errors** | Faded receipts or unusual layouts may produce incorrect data. | Enforce mandatory user review and correction screen before saving; provide easy manual completion fallback. |
| **AI hallucination** | Generative assistant could provide incorrect calculations or financial advice. | Restrict assistant to read-only SQL/vector retrieval of stored facts; decline investment and banking queries. |
| **API latency and costs** | External OCR and AI API calls could become slow or exceed student budgets. | Process OCR asynchronously with clear loading indicators; cache structured results; use lightweight model tiers. |
| **Intermittent mobile connectivity** | Network drops in Pakistan could cause failed data saves. | Queue drafts locally in session memory; enforce idempotent retry logic to prevent duplicate transactions. |

### 6.6 Research and Validation Limitations
The project research is based on qualitative findings from 22 interviews and surveys, informal observation and public competitor listings.
Raw audio recordings, questionnaires and signed consent forms are not archived in the repository.
Findings guide user-centred design choices rather than establishing statistical market sizing.
Detailed verification items (including participant records and competitor screenshots) are tracked in `00_Project_Governance/open_issues_for_team.md`.

---

## 7. Conclusion

DailyKhata addresses the core reasons why consumers stop tracking expenses: typing fatigue, scattered cash receipts and lack of useful insights after logging.
By combining receipt OCR, quick text entry and voice capture with a solid double-entry accounting foundation, purchase-line tracking, proactive budgeting and a read-only AI assistant, DailyKhata provides a complete personal expense solution tailored for Pakistani users.
The project plan establishes clear scope boundaries, testable requirements and practical engineering mitigations, ensuring successful delivery by the four-student team within academic deadlines.
