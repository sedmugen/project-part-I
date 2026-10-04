# DailyKhata Panel Defense Preparation Guide

---

## 1. Team Speaking Order & Role Allocations

The 15-minute presentation is divided across the four team members, aligned with the five panel evaluation areas:

| Speaker | Team Member Role | Assigned Presentation Sections | Primary Defense Focus |
| :--- | :--- | :--- | :--- |
| **Speaker 1** | Team Lead & Product Architect | Overview, Problem Statement, Vision & Scope | High-level problem, scope fence, user pain points |
| **Speaker 2** | Lead Systems & Backend Engineer | Functional Requirements (Core Engine & Management) | Double-entry architecture, purchase lines, data model |
| **Speaker 3** | UI/UX & Elicitation Specialist | Requirement Elicitation & Target Market | 22 interviews/surveys, field observation, personas |
| **Speaker 4** | AI/Vision Integration & QA Lead | Competitor Matrix, Feasibility, Quality Targets & Close | OCR testing, Price Diary comparison, feasibility, privacy |

---

## 2. Props & Equipment Checklist

Ensure all items are packed, tested, and staged at least 30 minutes before the defense session:

- [ ] **Physical Receipt Bundle:** At least 5 real printed Pakistani receipts (1 supermarket thermal receipt with 5+ items, 1 pharmacy receipt, 1 utility bill, 1 restaurant cash bill, and 1 faded/wrinkled receipt to demonstrate edge cases).
- [ ] **Printed Proposal Documents:** 4 spiral-bound copies of `Proposal_Document.md` (3 for panel evaluators, 1 for team reference).
- [ ] **Primary Laptop:** Fully charged, display sleep disabled, resolution set to 1920x1080, running the presentation slides.
- [ ] **Backup Laptop / USB Drive:** Slide deck pre-loaded on a secondary laptop and a FAT32 USB drive.
- [ ] **Offline PDF Slide Deck:** Standalone PDF export of the slides in case presentation software fails.
- [ ] **Wireless Presentation Clicker:** Tested with fresh AAA batteries, plus a spare pair of batteries.
- [ ] **Display Adapters:** HDMI-to-USB-C and HDMI-to-VGA dongles for the university projector.
- [ ] **Offline Audio/Screen Recording:** Voice recorder or phone on airplane mode to record panel questions and feedback.

---

## 3. Top 20 Likely Panel Questions & Honest Answer Outlines

### Category 1: Problem Statement (Score: 20 Marks)

#### Q1: "Why do we need another expense tracker when Excel, WhatsApp notes, and dozens of apps already exist?"
- **Honest Answer:** Excel and phone notes require complete manual typing, which participants abandon within two to three weeks. Generic apps record only single lump-sum amounts per receipt. None decompose grocery bills into individual items, track staple price inflation per kilogram, or provide balanced double-entry records behind simple categories.

#### Q2: "Isn't cash spending declining in Pakistan with Easypaisa and JazzCash? Why focus on paper receipts and cash?"
- **Honest Answer:** While digital wallets are growing, cash remains the dominant medium for daily groceries, street vendors, public transport, and neighbourhood stores in Pakistan. Furthermore, supermarket chains and pharmacies still issue physical printed receipts. DailyKhata bridges this exact informal cash-and-paper gap where automated bank syncing is impossible.

#### Q3: "Why not include automatic SMS parsing from Pakistani banks to log transactions?"
- **Honest Answer:** SMS parsing works only for formal bank accounts and digital wallets. It captures none of the informal cash purchases or multi-item supermarket receipts that make up household budgets. Additionally, SMS parsing introduces Android permission risks and cannot extract item-level details from a grocery bill.

#### Q4: "You include small shopkeepers as secondary users. Doesn't that blur your personal expense focus?"
- **Honest Answer:** No, the boundary is strictly enforced. Usman Raza uses the exact same personal expense ledger strictly for shop petty cash and supplier receipts. We explicitly exclude sales ledgers, customer credit (udhaar), inventory stock, and point-of-sale features.

---

### Category 2: Product Vision & Scope (Score: 20 Marks)

#### Q5: "Is this scope realistic for four undergraduate students to build in two semesters?"
- **Honest Answer:** Yes, because we use a strict scope fence and managed APIs. We are not building an OCR model or foundation LLM from scratch; we integrate managed APIs like Google Vision and Gemini. We use a fixed default Chart of Accounts and automated posting templates, meaning we do not build complex accounting configuration screens. Our focus is the end-to-end user workflow.

#### Q6: "Why is double-entry bookkeeping a Must Have for a personal expense app? Isn't that over-engineering?"
- **Honest Answer:** Double-entry is the mathematical foundation of reliable financial systems. Without equal debits and credits, complex edits, refunds, unpaid bills, and multi-category receipts cause silent calculation drift. Placing double-entry behind familiar labels ensures our summaries and AI answers are grounded in mathematically consistent records, without exposing accounting jargon to the user.

#### Q7: "How does your accounting layer work if ordinary users never see account codes or journals?"
- **Honest Answer:** When a user saves a Rs. 2,500 grocery purchase, the app executes a predefined posting template: Debit `Groceries Expense` (category account) Rs. 2,500 and Credit `Cash` (asset account) Rs. 2,500. For an unpaid Rs. 4,000 electricity bill, it Debits `Utilities Expense` and Credits `Bills Payable` (liability account). Users only select categories and payment methods; the engine handles balanced posting behind the scenes.

#### Q8: "Why are budgeting and upcoming payments in scope, but automated recurring payments out of scope?"
- **Honest Answer:** Personal budgeting and one-off upcoming payments are essential for calculating actual available spending capacity (`budget - spent - unpaid bills`). Automated recurring execution requires background payment scheduler daemons and bank APIs, which introduce regulatory, security, and delivery risks outside student project boundaries.

---

### Category 3: Functional Requirements (Score: 20 Marks)

#### Q9: "How exactly will you measure OCR extraction accuracy?"
- **Honest Answer:** We use a benchmark test suite of 20 consented physical receipts representing varied print qualities and layouts. We measure two separate rates: (1) Payable total extraction accuracy (target: 85%), and (2) Purchase line-item extraction accuracy (target: 70%). Errors are documented separately from user corrections, and mandatory review guarantees that wrong machine proposals never enter the ledger unreviewed.

#### Q10: "What happens when OCR fails completely on a crumpled or faded receipt?"
- **Honest Answer:** The system provides graceful degradation. If OCR confidence is too low or processing times out (60-second limit), the user is notified with clear feedback and given two immediate options: re-take the photo or open an empty manual entry draft pre-populated with the current date.

#### Q11: "Explain how purchase-line discounts affect product price history."
- **Honest Answer:** Discounts are stored directly on the individual purchase-line record. If a detergent costs Rs. 200 with a Rs. 20 promotional discount, the line total is Rs. 180. The item price history records the net unit rate of Rs. 180, preventing promotional discounts from distorting price trends over time.

#### Q12: "How do you calculate 'Available to Spend' and what prevents a user from overspending?"
- **Honest Answer:** The formula is `Available to Spend = Monthly Budget - Recorded Spent - Unpaid Upcoming Payments`. DailyKhata does not block purchases, because users must remain in control of their real-world spending. Instead, it provides clear in-app warning alerts at 80% and exceeded alerts at 100% (proposed thresholds marked TODO).

---

### Category 4: Requirement Elicitation (Score: 20 Marks)

#### Q13: "How were the 22 interviews and surveys conducted? Where is the data?"
- **Honest Answer:** Fieldwork was conducted qualitatively across peers, family members, hostel students, and local shopkeepers using in-person semi-structured interviews (10 to 15 minutes) and short question forms. We explored recording habits, update frequency, and reasons for app abandonment. We acknowledge that raw audio and signed consent forms were not archived in the repository, so findings are presented qualitatively to justify design decisions rather than as population-wide statistics.

#### Q14: "Are your five personas actual interview participants?"
- **Honest Answer:** No. As clarified in our documentation, the five personas are synthesized design profiles representing our target demographic archetypes (homemaker, student, professional, shopkeeper, spouse). Only three participant statements (Ayesha, Hamza, Usman) are preserved verbatim as qualitative evidence.

#### Q15: "Why did you conduct point-of-sale observation, and what did you learn?"
- **Honest Answer:** Observation in university canteens and shops revealed that small cash transactions are rarely recorded at the moment of payment. Users delay entry by hours or days, which leads to forgotten purchases and rounded estimates. This directly justified our retrospective expense dating, quick editing, and voice capture features.

#### Q16: "Are budgeting and upcoming payments findings from your interviews?"
- **Honest Answer:** No. We explicitly state in Deliverable 2 and the Proposal that personal budgeting, upcoming payments, and the balanced accounting foundation are engineering design decisions formulated by our team, not direct feature requests from interviewees.

---

### Category 5: Target Market & Feasibility (Score: 20 Marks)

#### Q17: "Price Diary already has AI receipt scanning, voice entry, and product price history. Doesn't that make DailyKhata pointless?"
- **Honest Answer:** No. Price Diary is built for store-to-store price comparison and crowdsourced deals; it lacks a solid personal accounting base, monthly category budgets, upcoming payment tracking, local Pakistani category labels (such as Ration), and conversational assistant querying over private records. DailyKhata integrates capture with a balanced double-entry ledger, budget tracking, and grounded conversational analytics tailored for Pakistan.

#### Q18: "How do you ensure user financial privacy when sending receipt images and data to external cloud APIs?"
- **Honest Answer:** We apply data minimization. External OCR APIs receive only the cropped receipt image, and external language model APIs receive only sanitized financial text queries without user identities or account credentials. All client-server communication uses certificate-validated TLS, passwords use salted adaptive hashing, and the assistant has read-only access strictly isolated to the authenticated user's records.

#### Q19: "What is your fallback plan if third-party AI or OCR APIs become too slow or expensive?"
- **Honest Answer:** Our architecture uses modular interface abstractions with deterministic test doubles (NFR-18). If commercial cloud vision APIs prove too costly during prototyping, the OCR layer can swap to self-hosted open-source Tesseract OCR. If LLM latency is high, conversational queries fall back to structured SQL query templates.

#### Q20: "What happens if a user is offline with poor mobile connectivity in Pakistan?"
- **Honest Answer:** Core saving operations store data locally in session memory. Under our Could Have scope (`FR-OPT-09`), users can log cash expense drafts offline. Full offline OCR and on-device LLMs are excluded because mobile hardware cannot reliably execute large vision-language models without severe latency. When connectivity returns, pending drafts sync cleanly with idempotent checks to prevent duplicate records.

---

## 4. Final Defense Tips for the Team

1. **Own Your Design Decisions:** When the panel asks about double-entry, budgeting, or purchase lines, proudly state that they are deliberate engineering design decisions, not fabricated interview quotes. Evaluators respect intellectual honesty.
2. **Never Say a Feature is Built:** Every feature is *proposed* for implementation in Deliverable 4/FYP-II. Use future tense: "The system will validate...", "Our proposed test suite checks...".
3. **Control the Demonstration:** If asked to show receipts, pull out your physical Pakistani receipts to illustrate why thermal paper fades and why line-item discounts require net unit rate tracking.
4. **Speak in Plain English:** Avoid buzzwords like "boasts", "leverages cutting-edge AI", or "seamless paradigm". Speak simply, clearly, and directly.