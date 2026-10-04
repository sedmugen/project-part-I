# DailyKhata Presentation Slide Plan

---

### Slide 1: Opening
- **Visual Image:** A split-screen montage showing five real-world ways people track spending in Pakistan: a handwritten paper diary, a messy phone notepad note, a crumpled grocery receipt, a complex spreadsheet, and a confusing generic finance app.
- **On-Screen Text (Huge):**
  > **DailyKhata**
  > 
  > Everyone tracks money.
  > Nobody keeps doing it.
- **Speaker Line:** "Everyone tries to track their daily spending, but almost everyone gives up after two weeks because manual upkeep is exhausting."

---

### Slide 2: Problem Statement
- **Visual Image:** A close-up photograph of a faded paper receipt lying next to cash notes on a table.
- **On-Screen Text (Huge):**
  > Paper receipts fade and get lost.
  > 
  > Cash purchases go unrecorded.
  > 
  > Typing every item by hand is too much work.
- **Speaker Line:** "When recording every rupee feels like homework, your expense history stays broken, incomplete, and useless."

---

### Slide 3: Vision and Scope
- **Visual Image:** A clean mock-up of the DailyKhata mobile screen showing a confirmed grocery bill transforming into organized categories and clean monthly totals.
- **On-Screen Text (Huge):**
  > Snap a receipt. Speak a cash ride.
  > 
  > Clean double-entry accounts behind simple words.
  > 
  > Instant answers from your own records.
  > 
  > **From Khata to Knowledge.**
- **Speaker Line:** "DailyKhata turns scattered cash and paper expenses into structured financial intelligence, giving everyday people instant clarity over their money."

---

### Slide 4A: Functional Requirements: Core Engine (Must Have)
- **Flag on Length:** Detailed slide by design. Kept to short, punchy bullet statements.
- **Visual Image:** A clean diagram showing three input arrows (Camera, Keyboard, Voice) flowing through a mandatory human checkmark into a balanced ledger.
- **On-Screen Text:**
  > **Must Have: Capture, Accounting & Product Intelligence**
  > - Secure account registration and session login (FR-AUTH-01 to 03)
  > - Manual quick form for expenses without receipts (FR-CAP-01)
  > - Quick text parsing for cash expenses (FR-CAP-02)
  > - Voice expense entry with editable transcript (FR-CAP-03)
  > - Camera photo and receipt image upload (FR-OCR-01)
  > - Structured extraction of store, date, items, prices, discounts and total (FR-OCR-02)
  > - Mandatory user review and edit screen before saving (FR-OCR-03)
  > - Auto-categorisation with local labels like Ration (FR-CAT-01)
  > - Internal Chart of Accounts with category mapping (FR-CAT-02)
  > - Balanced double-entry foundation: debits equal credits (FR-CAT-03)
  > - Multi-tier product identity preserving brands (FR-PROD-01)
  > - Net unit price tracking after line discounts (FR-PROD-02)
  > - Equivalent-unit price comparison across pack sizes (FR-PROD-03)
  > - Purchase-line records with dedicated product ledger (FR-PROD-04)
- **Speaker Line:** "Our core engine takes receipts, text, or voice, insists that you confirm the numbers, and stores every line item in balanced double-entry accounts."

---

### Slide 4B: Functional Requirements: Management & Insights (Must Have)
- **Flag on Length:** Detailed slide by design. Kept to short, punchy bullet statements.
- **Visual Image:** A split mobile UI preview showing a monthly budget progress bar next to a conversational AI query answer.
- **On-Screen Text:**
  > **Must Have: History, Budgets, Obligations & AI Assistant**
  > - Confirmed expense ledger sorted by purchase date (FR-LED-01)
  > - Search and filtering by store, item, date and price (FR-LED-02)
  > - Consistent editing and deletion across all totals (FR-LED-03)
  > - Monthly spending totals and visual dashboard (FR-LED-04)
  > - Set, edit and delete monthly overall and category budgets (FR-BUD-01)
  > - Real-time spent, remaining and percent-used tracking (FR-BUD-02)
  > - In-app warning alerts at 80% and exceeded alerts at 100% (FR-BUD-03)
  > - Available to spend: budget minus spent minus unpaid bills (FR-BUD-04)
  > - Track one-off upcoming payments with due dates (FR-UPAY-01)
  > - Unpaid bills excluded from expenses but deducted from spendable funds (FR-UPAY-02)
  > - One-click conversion to expense draft upon payment (FR-UPAY-03)
  > - Visual past-due flags without auto-posting (FR-UPAY-04)
  > - Grounded, read-only AI Financial Assistant answering spending questions (FR-AI-01 to 04)
- **Speaker Line:** "You get proactive monthly budgets, dynamic available-to-spend tracking, upcoming bill reminders, and a conversational assistant that knows your records."

---

### Slide 4C: Functional Requirements: Extensions (Should Have & Could Have)
- **Flag on Length:** Detailed slide by design. Grouped clearly by priority tier.
- **Visual Image:** A sleek phone graphic highlighting an Urdu right-to-left interface toggle and a clean PDF export report.
- **On-Screen Text:**
  > **Should Have**
  > - English and Urdu bilingual interface with RTL layout (FR-OPT-02)
  > - CSV and PDF transaction export with sanitized fields (FR-OPT-03)
  > - Copy previous month's budget forward (FR-BUD-05)
  > - Custom labels for predefined categories (FR-OPT-04)
  > - Visual spending charts and category graphs (FR-OPT-05)
  > - Dedicated month-to-month comparison screen (FR-OPT-06)
  > - Long-term receipt photo image archive (FR-OPT-07)
  > 
  > **Could Have**
  > - User-created custom categories and mappings (FR-OPT-08)
  > - Offline draft queuing on device (FR-OPT-09)
  > - Local expense logging reminder notifications (FR-OPT-10)
  > - Exportable summary for family review (FR-OPT-11)
- **Speaker Line:** "Everything essential is Must Have, while Urdu localization, exports, and offline drafts form our secondary delivery tiers."

---

### Slide 5: Requirement Elicitation
- **Visual Image:** A simple horizontal 4-step graphic showing people talking, an observer watching a cash purchase, app store icons, and an engineering blueprint.
- **On-Screen Text (Huge):**
  > **How We Listened**
  > 
  > **22 Interviews & Surveys:** To uncover why users abandon tracking apps.
  > 
  > **Point-of-Sale Observation:** To see how unrecorded cash purchases slip away.
  > 
  > **Competitor App Testing:** To expose missing staple price histories and rigid categories.
  > 
  > **Engineering Document Analysis:** To design balanced accounting and safe AI grounding.
- **Speaker Line:** "We based our design on real friction uncovered across 22 interviews, shop observation, competitor audits, and strict accounting rules."

---

### Slide 6: Target Market & Personas
- **Visual Image:** Three distinct user profile portrait photos: a homemaker holding a supermarket receipt, a young professional at a laptop, and a university student on campus.
- **On-Screen Text (Huge):**
  > **Who DailyKhata Is For**
  > 
  > **Ayesha Tariq (34):** Homemaker. Tracks weekly groceries, cash, and staple price inflation.
  > 
  > **Bilal Ahmed (27):** Salaried Professional. Wants zero-friction monthly reconciliation and instant answers.
  > 
  > **Hamza Sheikh (21):** Student. Needs quick text and voice logging for canteen and ride expenses.
  > 
  > *Secondary: Usman Raza (41, Shopkeeper petty cash) & Zubair Hassan (Family review).*
- **Speaker Line:** "We built DailyKhata for Ayesha managing her household groceries, Hamza logging campus cash, and Bilal reconciling his monthly salary."

---

### Slide 7: Competitive Matrix
- **Flag on Length:** Matrix table contains comprehensive comparison rows. Formatted for high visual impact.
- **Visual Image:** A clear side-by-side comparison matrix with green checkmarks under DailyKhata.
- **On-Screen Text:**
  > | Feature (Must Have) | DailyKhata | Smart Expense | Cortix SL | Raqam | Price Diary | Spendee |
  > | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  > | Pakistani Rupee (PKR) Focus | **Yes** | Yes | Yes | Yes | No | Yes |
  > | Voice Cash Expense Entry | **Yes** | No | Yes | No | Yes | No |
  > | Receipt Scanning (OCR) | **Yes** | Yes | Yes | Yes | Yes | Yes |
  > | Extracted Purchase Line Items | **Yes** | No | No | Yes | Yes | No |
  > | Text Entry Without Receipt | **Yes** | Yes | Yes | Yes | Yes | Yes |
  > | Mandatory Pre-Save Review Screen | **Yes** | Yes | Yes | Yes | Yes | Yes |
  > | Local Labels (e.g. Ration) | **Yes** | Yes | No | No | No | No |
  > | Product Price History Over Time | **Yes** | No | No | No | Yes | No |
  > | Unit Price Comparison (per kg) | **Yes** | No | No | No | No | No |
  > | Grounded AI Assistant on Records | **Yes** | No | No | Yes | No | No |
  > | Monthly Category Budgets | **Yes** | No | Yes | Yes | No | Yes |
  > | Upcoming Payments & Overdue Flags | **Yes** | No | No | No | No | Yes |
  > | Balanced Double-Entry Foundation | **Yes** | No | No | No | No | No |
- **Speaker Line:** "Existing apps stop at static receipt totals; DailyKhata is the only app that decomposes your receipt into purchase lines, unit price history, and balanced double-entry accounts."

---

### Slide 8: Feasibility & Close
- **Visual Image:** A bold, high-contrast final slide showing the DailyKhata app logo and icon centered on a clean dark background.
- **On-Screen Text (Huge):**
  > **Feasible. Focused. Ready.**
  > 
  > 4 CS Students. 2 Semesters.
  > 
  > Managed vision and language APIs.
  > 
  > Fixed default Chart of Accounts.
  > 
  > Zero banking API risks.
  > 
  > **DailyKhata: Personal Finance That Actually Works.**
- **Speaker Line:** "By relying on proven managed APIs, an automated accounting core, and a clear scope fence, our four-student team is ready to deliver DailyKhata on schedule."