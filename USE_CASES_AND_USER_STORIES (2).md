## 2. User Stories

**US-001**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to register and give my consent, so that I can have my own account and know how my data is used. |
| Use case | UC-001 |
| Requirements | FR-AUTH-001, FR-AUTH-002, FR-AUTH-003 |
| Priority | Must Have |
| Acceptance criteria | 1. No account is created without I agree<br>2. The privacy policy and group statistics notice are shown first<br>3. A verification email is sent |

**US-002**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to log in, log out and reset a forgotten password, so that only I can use my account. |
| Use case | UC-002 |
| Requirements | FR-AUTH-004, FR-AUTH-009, FR-AUTH-010, NFR-SEC-002, NFR-SEC-003, NFR-SEC-004 |
| Priority | Must Have |
| Acceptance criteria | 1. Login is slowed after 5 wrong tries in 15 minutes<br>2. Messages do not reveal whether an email exists<br>3. The session ends after 30 minutes of no use or 24 hours of active use |

**US-003**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to manage my profile and password, so that my settings stay correct. |
| Use case | UC-003 |
| Requirements | FR-AUTH-006, FR-AUTH-007, NFR-SEC-001 |
| Priority | Must Have |
| Acceptance criteria | 1. A password has 12 to 64 characters<br>2. Home city and area are optional |

**US-004**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to delete my account in the app or ask on the web, so that my data is removed. |
| Use case | UC-004 |
| Requirements | FR-AUTH-008, FR-AUTH-011, FR-PRIV-005, NFR-REL-002 |
| Priority | Must Have |
| Acceptance criteria | 1. Data is hidden at once<br>2. Live data and photos are erased and statistics updated within 24 hours<br>3. Backups expire within 30 days |

**US-005**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to add an expense manually, so that I can record cash spending. |
| Use case | UC-005 |
| Requirements | FR-ENTRY-001, FR-ENTRY-005, NFR-USAB-001 |
| Priority | Must Have |
| Acceptance criteria | 1. The amount is above zero with up to 2 decimal places<br>2. A future date is rejected |

**US-006**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to add an expense by quick text, so that I can record it without a long form. |
| Use case | UC-006 |
| Requirements | FR-ENTRY-002, FR-CAT-001 |
| Priority | Must Have |
| Acceptance criteria | 1. "Rickshaw 350 rupees" gives a draft of 350<br>2. "yesterday" uses Asia/Karachi time<br>3. Nothing is saved before Save |

**US-007**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to add an expense by voice, so that I can record it without typing. |
| Use case | UC-007 |
| Requirements | FR-ENTRY-003, FR-PRIV-006 |
| Priority | Must Have |
| Acceptance criteria | 1. The text can be edited<br>2. I am told before first use that data goes to an outside service<br>3. Speech failure offers retry or typing |

**US-008**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to scan a receipt, so that I do not have to type every item. |
| Use case | UC-008 |
| Requirements | FR-OCR-001, FR-OCR-002, FR-OCR-003, FR-OCR-005, NFR-COMP-002, NFR-PERF-002, NFR-PERF-004, NFR-SEC-005 |
| Priority | Must Have |
| Acceptance criteria | 1. JPEG or PNG up to 10 MB is accepted<br>2. Retry or manual entry is offered at 60 seconds<br>3. Targets are 85% of final totals and 70% of item lines |

**US-009**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to check and correct a draft before saving, so that my records are right. |
| Use case | UC-009 |
| Requirements | FR-ENTRY-004, FR-ENTRY-006, FR-ENTRY-007, FR-ENTRY-008, FR-ENTRY-009, FR-ENTRY-010, FR-OCR-004, FR-CAT-001, FR-CAT-002, FR-COA-001, FR-COA-002, NFR-REL-001 |
| Priority | Must Have |
| Acceptance criteria | 1. Nothing is saved until I tap Save<br>2. Item totals plus charges equal the final bill<br>3. Same store, date and total shows a duplicate warning<br>4. Optional details can stay empty |

**US-010**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to view my home screen and history and search it, so that I can see where my money goes. |
| Use case | UC-010 |
| Requirements | FR-LEDGER-001, FR-LEDGER-002, FR-LEDGER-004, FR-AUTH-005, NFR-PERF-001, NFR-USAB-002, NFR-COMP-001 |
| Priority | Must Have |
| Acceptance criteria | 1. Only my records are shown<br>2. History is newest first<br>3. Search and home load within 3 seconds in at least 19 of 20 tries |

**US-011**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to edit or delete an expense, so that mistakes can be corrected. |
| Use case | UC-011 |
| Requirements | FR-LEDGER-003, FR-COA-002 |
| Priority | Must Have |
| Acceptance criteria | 1. Totals, budgets, Product Ledger and bookkeeping update<br>2. Delete asks for confirmation<br>3. A change made elsewhere gives a warning |

**US-012**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to see a product's history in the Product Ledger, so that I can notice price changes. |
| Use case | UC-012 |
| Requirements | FR-PRICE-001, FR-PRICE-002, FR-PRICE-003 |
| Priority | Must Have |
| Acceptance criteria | 1. Price after discount is used<br>2. Different brands and pack sizes are not merged<br>3. 500 g at Rs. 350 shows as Rs. 700 per kg |

**US-013**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to set and watch monthly budgets, so that I can control my spending. |
| Use case | UC-013 |
| Requirements | FR-BUD-001, FR-BUD-002, FR-BUD-003, FR-BUD-004 |
| Priority | Must Have |
| Acceptance criteria | 1. A warning appears at 80% and an alert at 100%<br>2. Saving is never blocked<br>3. A negative result shows "Over by Rs. X" |

**US-014**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to manage upcoming bills, so that I keep money aside for them. |
| Use case | UC-014 |
| Requirements | FR-BILL-001, FR-BILL-002, FR-BILL-003 |
| Priority | Must Have |
| Acceptance criteria | 1. A bill has a name, amount, due date and category<br>2. An unpaid bill is not an expense<br>3. A late bill is marked overdue |

**US-015**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to mark an upcoming bill as paid, so that the payment is counted once. |
| Use case | UC-015 |
| Requirements | FR-BILL-004 |
| Priority | Must Have |
| Acceptance criteria | 1. A draft opens<br>2. I check amount, date and payment method<br>3. The bill stays unpaid if the draft is discarded |

**US-016**

| Field | Content |
| :--- | :--- |
| Story | As a User, I want to ask the Personal Money Assistant about my spending, so that I can get simple answers quickly. |
| Use case | UC-016 |
| Requirements | FR-AI-001, FR-AI-002, FR-AI-003, FR-AI-004, FR-AI-005, NFR-REL-003 |
| Priority | Must Have |
| Acceptance criteria | 1. It uses only my records<br>2. It says when data is missing<br>3. It cannot change records<br>4. It offers retry at 60 seconds |

**US-017**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to log in to the Admin Dashboard with two steps, so that only Admins can use it. |
| Use case | UC-017 |
| Requirements | FR-ADMIN-001, NFR-SEC-006 |
| Priority | Must Have |
| Acceptance criteria | 1. Nobody can sign up as Admin<br>2. The session ends after 15 minutes of no use<br>3. A User account cannot log in |

**US-018**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to view group statistics and platform health, so that I can study trends and look after the platform. |
| Use case | UC-018 |
| Requirements | FR-ADMIN-005, FR-ADMIN-007, FR-ANLY-001, FR-ANLY-002, FR-ANLY-003, FR-ANLY-004, FR-ANLY-005, FR-ANLY-006, FR-ANLY-007, FR-PRIV-001, FR-PRIV-002, FR-PRIV-003, FR-PRIV-004, NFR-PERF-003 |
| Priority | Must Have |
| Acceptance criteria | 1. A value needs at least 10 users and 20 purchases<br>2. A hidden value is never shown as 0<br>3. Made-up data is labelled "Synthetic Demo Mode" |

**US-019**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to build a Custom Explorer report, so that I can compare groups. |
| Use case | UC-019 |
| Requirements | FR-ANLY-007, FR-ANLY-008, FR-PRIV-002, FR-PRIV-003 |
| Priority | Must Have |
| Acceptance criteria | 1. Only the fixed measures, groups and filters are offered<br>2. Very narrow filters are blocked<br>3. Filter sets can be saved |

**US-020**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to export a report as CSV or PDF, so that I can use the results outside the Admin Dashboard. |
| Use case | UC-020 |
| Requirements | FR-ANLY-009, FR-PRIV-002 |
| Priority | Must Have |
| Acceptance criteria | 1. The export follows the screen's privacy rules<br>2. Hidden values stay hidden |

**US-021**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to manage shared lists, so that names and categories stay consistent. |
| Use case | UC-021 |
| Requirements | FR-ADMIN-002, FR-CAT-002, FR-COA-001 |
| Priority | Must Have |
| Acceptance criteria | 1. Categories, account templates, brands, product types, stores and areas can be managed<br>2. Changes are logged |

**US-022**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to manage a User's account status, so that I can help with account problems. |
| Use case | UC-022 |
| Requirements | FR-ADMIN-003 |
| Priority | Must Have |
| Acceptance criteria | 1. An account is found by email<br>2. It can be suspended, reactivated or sent a reset link<br>3. No spending data is shown |

**US-023**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to view the activity log, so that Admin actions can be checked. |
| Use case | UC-023 |
| Requirements | FR-ADMIN-004 |
| Priority | Must Have |
| Acceptance criteria | 1. Logins, searches, filters, exports, list changes and account actions are listed<br>2. The log cannot be edited |

**US-024**

| Field | Content |
| :--- | :--- |
| Story | As an Admin, I want to raise privacy limits, so that group statistics can be protected more strictly. |
| Use case | UC-018 |
| Requirements | FR-ADMIN-006 |
| Priority | Must Have |
| Acceptance criteria | 1. A limit cannot go below the safety minimum<br>2. The user limit never goes below 5<br>3. TO BE DECIDED: which use case covers raising privacy limits? |
