## 1. Business Requirements

| Code | Business requirement | Source (`APP_OVERVIEW.md`) |
| :--- | :--- | :--- |
| BR-001 | DailyKhata shall help people in Pakistan keep track of personal and household spending in PKR. | Section 1 |
| BR-002 | DailyKhata shall let Users add expenses from forms, text, voice and receipts, and check them before saving. | Section 1, 2 |
| BR-003 | DailyKhata shall help Users see where their money goes and how product prices change. | Section 1, 2 |
| BR-004 | DailyKhata shall help Users stay inside a monthly budget and set money aside for unpaid bills. | Section 1, 2 |
| BR-005 | DailyKhata shall let Users ask simple questions about their own spending. | Section 1 |
| BR-006 | DailyKhata shall let Admins study group trends and look after the platform without seeing one person's records. | Section 2, 3.2 |

## 2. Functional Requirements

### 2.1 AUTH: Authentication and account

**FR-AUTH-001: Registration**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to register with a display name, email and password. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.1 |
| Acceptance criteria | 1. An account is created only after all three fields are given and I agree is tapped<br>2. A verification message is sent to the email<br>Error cases:<br>- A missing field or invalid email is rejected and no account is created<br>- A password outside 12 to 64 characters is rejected |

**FR-AUTH-002: Consent to privacy policy and group statistics**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the privacy policy and a separate group statistics notice before an account is created, and record consent. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.1, 4.2 |
| Acceptance criteria | 1. The notice states what data is used, why, what Admins never see and that account deletion removes the data<br>2. The consent date and policy version are saved<br>3. After an important policy change the User is asked to agree again<br>4. There is no switch to turn statistics off<br>Error cases:<br>- Without I agree, no account is created<br>- Installing from the Play Store is not recorded as consent |

**FR-AUTH-003: Email verification**

| Field | Content |
| :--- | :--- |
| Statement | The system shall send a message to verify the User's email address. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.1 |
| Acceptance criteria | 1. Completing verification marks the email as verified<br>Error cases:<br>- TO BE DECIDED: can an unverified User log in, and how long does the verification link stay valid? |

**FR-AUTH-004: Log in**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to log in with email and password. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.1 |
| Acceptance criteria | 1. Correct details open the User's own account<br>Error cases:<br>- Wrong details are refused without revealing whether the email exists<br>- TO BE DECIDED: what does a suspended User see at log in? |

**FR-AUTH-005: Own data only**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow each User to reach only that User's own data. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 3.1, 16 |
| Acceptance criteria | 1. Every read, edit and delete is checked against the logged-in account<br>Error cases:<br>- A request without login, or for another User's record, is refused and no data is returned |

**FR-AUTH-006: Profile and settings**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to change the display name, choose the default summary month and optionally set a home city and area. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.3 |
| Acceptance criteria | 1. Saved values remain after logging in again<br>2. The app works with no home city or area set<br>Error cases:<br>- No street address is requested<br>- TO BE DECIDED: what are the rules for an empty or very long display name? |

**FR-AUTH-007: Change password**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to change the account password. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.3 |
| Acceptance criteria | 1. The new password works and the old one does not<br>Error cases:<br>- A new password outside 12 to 64 characters is rejected |

**FR-AUTH-008: Account deletion in the app**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to delete the whole account inside the app. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.3, 16 |
| Acceptance criteria | 1. Data is hidden at once<br>2. Live data and photos are erased within 24 hours<br>3. Backups expire within 30 days<br>4. The data leaves group statistics within 24 hours<br>Error cases:<br>- TO BE DECIDED: how does the User confirm account deletion? |

**FR-AUTH-009: Log out**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to log out at any time. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.1 |
| Acceptance criteria | 1. After log out, personal data cannot be reached without logging in again<br>Error cases:<br>- A request from the ended session is refused |

**FR-AUTH-010: Password reset**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to reset a forgotten password by email. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.3 |
| Acceptance criteria | 1. The new password works and the old one does not<br>Error cases:<br>- A new password outside 12 to 64 characters is rejected<br>- A reset request does not reveal whether the email exists |

**FR-AUTH-011: Account deletion request on the web**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to request account deletion from a web page. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 4.3, 16 |
| Acceptance criteria | 1. A valid request leads to the same erasure times as deletion in the app<br>Error cases:<br>- TO BE DECIDED: how is identity checked for a web request? |

### 2.2 ENTRY: Expense entry

**FR-ENTRY-001: Manual entry**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to create a draft from an amount, short description and date. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5, 5.1 |
| Acceptance criteria | 1. A valid past or present date is accepted<br>Error cases:<br>- A missing amount or date shows a field error |

**FR-ENTRY-002: Quick text entry**

| Field | Content |
| :--- | :--- |
| Statement | The system shall create a draft from a short typed note. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5 |
| Acceptance criteria | 1. "Rickshaw 350 rupees" gives a draft with amount 350<br>2. "yesterday" is read in Asia/Karachi time<br>Error cases:<br>- If no amount can be read, the User is asked to enter it<br>- no amount is invented |

**FR-ENTRY-003: Voice entry**

| Field | Content |
| :--- | :--- |
| Statement | The system shall turn a spoken note into editable text and create a draft from it. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5 |
| Acceptance criteria | 1. The User can correct the text before saving<br>Error cases:<br>- If speech cannot be turned into text, the User can retry or type the expense<br>- saved records are not affected |

**FR-ENTRY-004: Draft review and Save**

| Field | Content |
| :--- | :--- |
| Statement | The system shall save an expense only after the User checks the draft and taps Save. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5, 5.2 |
| Acceptance criteria | 1. The User can edit or discard any draft from any of the five entry methods<br>2. The entry method is recorded<br>3. The entry method is one of camera_ocr, upload_ocr, manual, text, voice or upcoming_payment<br>Error cases:<br>- A discarded draft saves nothing<br>- A retry after bad internet creates no duplicate |

**FR-ENTRY-005: Expense validation**

| Field | Content |
| :--- | :--- |
| Statement | The system shall accept only amounts above zero with up to 2 decimal places and dates that are today or earlier. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.1 |
| Acceptance criteria | 1. The purchase date decides the expense month<br>Error cases:<br>- Zero, negative, three decimal places and future dates are rejected with a field error |

**FR-ENTRY-006: Payment method**

| Field | Content |
| :--- | :--- |
| Statement | The system shall record one payment method for each expense, Cash (default) or Bank/Card. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.1 |
| Acceptance criteria | 1. The method is only a label and no bank is connected<br>2. No balances are shown<br>Error cases:<br>- A second payment method on the same expense cannot be selected<br>- There is no income or refund entry |

**FR-ENTRY-007: Bill totals, discounts and tax**

| Field | Content |
| :--- | :--- |
| Statement | The system shall require items plus tax, service charge, rounding and adjustments to equal the final bill exactly. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.3 |
| Acceptance criteria | 1. An item discount stays on its item<br>2. A whole-bill discount is shared by item price and leftover paisa go to the largest item<br>3. Tax and service charges are separate lines and are left out of price history<br>Error cases:<br>- A draft whose totals do not match cannot be saved<br>- Partly paid bills are not supported |

**FR-ENTRY-008: Possible duplicate warning**

| Field | Content |
| :--- | :--- |
| Statement | The system shall warn the User when a new expense has the same store, date and total as a saved one. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.3 |
| Acceptance criteria | 1. The User can still save after the warning<br>Error cases:<br>- No warning appears when store, date or total differs |

**FR-ENTRY-009: Optional details and location source**

| Field | Content |
| :--- | :--- |
| Statement | The system shall save an expense without requiring brand, store, area, pack size or time. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 15 |
| Acceptance criteria | 1. Empty details show as "Not recorded"<br>2. The home area only suggests a location<br>3. The source of the city and area is saved<br>Error cases:<br>- A home area is not treated as proof of where the purchase happened |

**FR-ENTRY-010: Expense analytics details**

| Field | Content |
| :--- | :--- |
| Statement | The system shall save with each expense the city, area and how they were found, optional purchase time and source, clean store link, entry method, edited-after-scan flag, item count and completeness flags. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 15 |
| Acceptance criteria | 1. Each field is filled from the receipt, the entry or the optional home area where available<br>Error cases:<br>- Unavailable values stay empty and are not guessed |

### 2.3 OCR: Receipt scanning

**FR-OCR-001: Receipt image input**

| Field | Content |
| :--- | :--- |
| Statement | The system shall accept a camera photo or uploaded JPEG or PNG receipt of up to 10 MB. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5, 5.2 |
| Acceptance criteria | 1. The file type and size are checked before scanning<br>2. A loading message is shown<br>3. Scanning is meant for clear printed receipts in English or Latin letters, usually with 3 to 12 items<br>Error cases:<br>- Other types, fake images and files over 10 MB are rejected before scanning |

**FR-OCR-002: Read and keep original text**

| Field | Content |
| :--- | :--- |
| Statement | The system shall read the text from the receipt and keep the original text unchanged. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.2 |
| Acceptance criteria | 1. Later edits to the draft do not change the original text<br>Error cases:<br>- If no text can be read, the User can retry or type the expense |

**FR-OCR-003: Extract receipt details**

| Field | Content |
| :--- | :--- |
| Statement | The system shall extract store name, store area, date, time, items, quantities, units, unit prices, item discounts, line totals and bill total. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.2, 15 |
| Acceptance criteria | 1. Unsure values are marked<br>2. Details not printed stay empty and show as "Not recorded"<br>Error cases:<br>- An unknown quantity is never set to 1 |

**FR-OCR-004: Receipt review**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow the User to correct any value, add or remove items, finish by hand or discard the receipt draft. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.2 |
| Acceptance criteria | 1. The draft includes the User's corrections when saved<br>2. The expense is flagged if edited after scanning<br>Error cases:<br>- A discarded draft saves no expense |

**FR-OCR-005: Scan failure and timeout**

| Field | Content |
| :--- | :--- |
| Statement | The system shall offer retry or manual entry when scanning fails or takes more than 60 seconds. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.2, 16 |
| Acceptance criteria | 1. The wait stops at 60 seconds with a retry option<br>Error cases:<br>- Saved records are unchanged and a retry creates no duplicate |

### 2.4 CAT: Categories

**FR-CAT-001: Category suggestion and confirmation**

| Field | Content |
| :--- | :--- |
| Statement | The system shall suggest a category for each expense and receipt item, which the User can confirm or change. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5.2, 6 |
| Acceptance criteria | 1. The saved record holds the User's choice<br>Error cases:<br>- TO BE DECIDED: if no category can be suggested, is Other used or must the User choose? |

**FR-CAT-002: Default categories**

| Field | Content |
| :--- | :--- |
| Statement | The system shall provide Ration, Food, Transport, Utilities, Healthcare, Household Supplies, Education, Clothing, Entertainment and Other as default categories. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 6 |
| Acceptance criteria | 1. The Admin can manage the list<br>Error cases:<br>- TO BE DECIDED: what happens to saved expenses if the Admin removes or changes a category? |

### 2.5 COA: Hidden bookkeeping

**FR-COA-001: Chart of Accounts**

| Field | Content |
| :--- | :--- |
| Statement | The system shall keep a hidden Chart of Accounts and link every category to a category account. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 6 |
| Acceptance criteria | 1. Products use a category account, not one account per product<br>2. Liabilities are supported in the structure only<br>3. Users never see account codes<br>Error cases:<br>- A category without a linked account cannot be used for saving |

**FR-COA-002: Double-entry record**

| Field | Content |
| :--- | :--- |
| Statement | The system shall record every saved expense as a journal entry with equal debits and credits. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 6, 8 |
| Acceptance criteria | 1. Edit and delete update the journal entry<br>Error cases:<br>- If both sides are not equal, or any part of the save fails, nothing is saved |

### 2.6 LEDGER: History, search and home

**FR-LEDGER-001: Expense history**

| Field | Content |
| :--- | :--- |
| Statement | The system shall list expenses from newest to oldest purchase date. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 8 |
| Acceptance criteria | 1. Expenses with the same date keep a fixed order<br>Error cases:<br>- With no expenses, an empty history state is shown |

**FR-LEDGER-002: Search and filter**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow search and filtering by date range, category, store or item words, and lowest and highest amount. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 8 |
| Acceptance criteria | 1. Filters can be combined<br>2. Category search includes items inside receipts<br>Error cases:<br>- No match shows an empty result<br>- TO BE DECIDED: how is a range where the lowest is above the highest handled? |

**FR-LEDGER-003: Edit and delete**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to edit or delete a saved expense and update all linked data. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 8 |
| Acceptance criteria | 1. Totals, bookkeeping, budgets, Product Ledger and price history are updated<br>2. Delete asks for confirmation<br>Error cases:<br>- If the expense changed elsewhere, the User is warned before saving<br>- Cancelling a delete changes nothing |

**FR-LEDGER-004: Home screen**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show this month's total, category totals, expense count, budget status and upcoming bills. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 8 |
| Acceptance criteria | 1. Category totals use receipt items, so no receipt is counted twice<br>Error cases:<br>- A month with no expenses shows zero totals and an empty state |

### 2.7 PRICE: Products and price history

**FR-PRICE-001: Receipt item records**

| Field | Content |
| :--- | :--- |
| Statement | The system shall save each receipt item with the 15 details in Section 7.2 and keep original text, clean name, exact product, brand, product type, category and hidden account separate. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 7.1, 7.2 |
| Acceptance criteria | 1. Different brands and pack sizes are never merged<br>Error cases:<br>- Missing values stay empty and are not guessed |

**FR-PRICE-002: Product Ledger**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show all past purchases of a product over time in the Product Ledger. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 7.3 |
| Acceptance criteria | 1. Price history uses the price after discount<br>Error cases:<br>- A product with no history shows an empty state |

**FR-PRICE-003: Unit price comparison**

| Field | Content |
| :--- | :--- |
| Statement | The system shall compare different pack sizes by price per unit when units are known and can be converted. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 7.3 |
| Acceptance criteria | 1. 500 g at Rs. 350 and 1 kg at Rs. 600 show Rs. 700 and Rs. 600 per kg<br>Error cases:<br>- If a size is missing or units cannot be converted, no comparison is made and the reason is shown |

### 2.8 BUD: Budgets

**FR-BUD-001: Manage budgets**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to set, change and delete an overall monthly budget and a budget for each category. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 9 |
| Acceptance criteria | 1. Changes are reflected at once<br>Error cases:<br>- TO BE DECIDED: are zero budgets allowed, and must category budgets fit inside the overall budget? |

**FR-BUD-002: Budget progress**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the amount spent, amount left and percentage used for each budget. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 9 |
| Acceptance criteria | 1. Rs. 4,000 spent from Rs. 10,000 shows 40% used and Rs. 6,000 left<br>Error cases:<br>- With no budget, no percentage is calculated |

**FR-BUD-003: Budget alerts**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show an in-app warning at 80% and a budget exceeded alert at 100%. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 9 |
| Acceptance criteria | 1. The alerts appear when spending reaches each level<br>Error cases:<br>- A budget never blocks saving an expense |

**FR-BUD-004: Available to spend**

| Field | Content |
| :--- | :--- |
| Statement | The system shall calculate available to spend as budget minus spent this month minus unpaid bills. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 10 |
| Acceptance criteria | 1. Unpaid bills means bills due this month and older overdue bills<br>2. A category budget subtracts only bills in that category<br>Error cases:<br>- A result below zero shows "Over by Rs. X"<br>- TO BE DECIDED: what is shown when no budget is set? |

### 2.9 BILL: Upcoming bills

**FR-BILL-001: Manage upcoming bills**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow a User to add, view, edit and delete a one-time upcoming bill with name, expected amount, due date and category. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 11 |
| Acceptance criteria | 1. Unpaid bills can be edited or deleted<br>2. Bills do not repeat<br>Error cases:<br>- A missing field shows a field error<br>- TO BE DECIDED: can a new bill have a past due date? |

**FR-BILL-002: Unpaid bill is not an expense**

| Field | Content |
| :--- | :--- |
| Statement | The system shall keep unpaid bills out of history, totals and bookkeeping. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 11 |
| Acceptance criteria | 1. An unpaid bill lowers available to spend only<br>Error cases:<br>- Adding a bill does not change this month's spending |

**FR-BILL-003: Overdue bills**

| Field | Content |
| :--- | :--- |
| Statement | The system shall mark an unpaid bill as overdue after its due date. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 11 |
| Acceptance criteria | 1. The mark appears after the due date<br>Error cases:<br>- A bill is never marked as paid or turned into an expense automatically |

**FR-BILL-004: Mark as paid**

| Field | Content |
| :--- | :--- |
| Statement | The system shall create a draft when the User taps Mark as paid. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 5, 11 |
| Acceptance criteria | 1. The User checks the real amount, date and payment method<br>2. The expense counts on the date paid<br>Error cases:<br>- If the draft is discarded, the bill stays unpaid |

### 2.10 AI: Personal Money Assistant

**FR-AI-001: Questions about own records**

| Field | Content |
| :--- | :--- |
| Statement | The system shall answer questions about the User's past expenses, totals, comparisons, repeated or high spending, budgets and unpaid bills. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 12 |
| Acceptance criteria | 1. Follow-up questions use the earlier context<br>2. Only the User's own saved records are used<br>Error cases:<br>- Missing data is stated<br>- no number is invented |

**FR-AI-002: Price comparison and saving suggestions**

| Field | Content |
| :--- | :--- |
| Statement | The system shall compare prices of products, brands and pack sizes and suggest ways to save from the User's records. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 12 |
| Acceptance criteria | 1. Facts, calculations and suggestions are shown separately<br>Error cases:<br>- If records are not enough, the Personal Money Assistant says so<br>- It never divides by zero for a percentage increase |

**FR-AI-003: Limits of the assistant**

| Field | Content |
| :--- | :--- |
| Statement | The system shall keep the Personal Money Assistant read-only and limited to the User's spending. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 12 |
| Acceptance criteria | 1. It cannot add, change or delete records or move money<br>Error cases:<br>- Stock, investment, tax, banking and unrelated questions are declined |

**FR-AI-004: Chat history**

| Field | Content |
| :--- | :--- |
| Statement | The system shall keep chat history with the account until the User deletes it or deletes the account. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 12, 15 |
| Acceptance criteria | 1. The User can delete the history<br>Error cases:<br>- Deleted history is no longer shown |

**FR-AI-005: Assistant failure**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show a loading sign for a question and stop with a retry option at 60 seconds. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. A retry can be started from the same question<br>Error cases:<br>- A failed outside service changes no saved records |

### 2.11 ADMIN: Admin access and management

**FR-ADMIN-001: Admin accounts and login**

| Field | Content |
| :--- | :--- |
| Statement | The system shall provide a separate Admin Dashboard login with a stronger password and two-step login for accounts created by the team. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 3.2, 14 |
| Acceptance criteria | 1. Admins are logged out after 15 minutes of no use<br>Error cases:<br>- Nobody can sign up as Admin<br>- A User account cannot log in as Admin<br>- TO BE DECIDED: what are the Admin password rules and the second step? |

**FR-ADMIN-002: Shared lists**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow an Admin to manage categories, account templates, brands, product types, stores and areas. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 3.2, 15 |
| Acceptance criteria | 1. Other spellings can be kept for stores and areas<br>Error cases:<br>- Changes are recorded in the activity log<br>- TO BE DECIDED: may a list entry that is in use be removed? |

**FR-ADMIN-003: Account status**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow an Admin to find an account by email to suspend it, reactivate it or send a password reset link. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 3.2 |
| Acceptance criteria | 1. Only account status, join month and city counts are shown as basic details<br>Error cases:<br>- No spending data is shown<br>- An unknown email shows no account |

**FR-ADMIN-004: Activity log**

| Field | Content |
| :--- | :--- |
| Statement | The system shall record every Admin login, search, filter, export, list change and account action. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 14 |
| Acceptance criteria | 1. The Admin can read the log<br>Error cases:<br>- The log cannot be edited |

**FR-ADMIN-005: Platform health**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the platform health measures listed in Section 13.2 G. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.2 G |
| Acceptance criteria | 1. Total expenses and receipt items recorded<br>2. Active users per day, week and month, and growth<br>3. Most active cities and areas<br>4. Most used categories<br>5. How complete the data is (items, store, area, time, brand, unit)<br>6. How often users correct scanned receipts<br>7. Uptime, errors, response time and API costs for scanning, voice and AI<br>Error cases:<br>- Missing data is shown as missing, not guessed |

**FR-ADMIN-006: Privacy limits**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow an Admin to raise privacy limits. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 3.2, 14 |
| Acceptance criteria | 1. A raised limit applies to all later charts, reports and exports<br>Error cases:<br>- A limit cannot be lowered below the safety minimum and the user limit never goes below 5<br>- Privacy protection cannot be turned off |

**FR-ADMIN-007: Synthetic Demo Mode**

| Field | Content |
| :--- | :--- |
| Statement | The system shall label screens that use made-up test data as "Synthetic Demo Mode". |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 20 |
| Acceptance criteria | 1. Made-up users cover areas such as DHA, Bahria Town and Johar Town<br>2. Real privacy limits stay on for real data<br>Error cases:<br>- Made-up data is never presented as real user data |

### 2.12 ANLY: Group analytics

**FR-ANLY-001: Places**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the group statistics for places listed in Section 13.2 A. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.2 A |
| Acceptance criteria | 1. Top products, stores and categories in each place<br>2. Average and middle (median) spending per visit and per month<br>3. Comparison between places, such as DHA and Bahria Town<br>4. Changes over time<br>5. Price of the same staple item in different places<br>Error cases:<br>- Small groups are hidden under FR-PRIV-002 |

**FR-ANLY-002: Products and brands**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the product and brand statistics listed in Section 13.2 B. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.2 B |
| Acceptance criteria | 1. Most and least bought products<br>2. Top brands and each brand's share within a product type<br>3. Popularity in different places<br>4. Rising and falling products<br>5. Average quantity and pack size<br>6. How often people buy the same product again<br>7. Discount frequency and price trends<br>Error cases:<br>- Different brands and pack sizes are not merged |

**FR-ANLY-003: Stores**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the store statistics listed in Section 13.2 C. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.2 C |
| Acceptance criteria | 1. Most and least visited stores<br>2. Growth or fall in visits<br>3. Average spending per visit<br>4. Top products and categories at each store<br>5. Reach across areas<br>6. Busy hours and days at each store<br>7. Average discount seen at each store<br>Error cases:<br>- Small groups are hidden under FR-PRIV-002 |

**FR-ANLY-004: Time**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the time patterns listed in Section 13.2 D. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.2 D |
| Acceptance criteria | 1. Busy and quiet hours and days<br>2. Weekly, monthly, pay-day and seasonal patterns (such as Ramadan, Eid and school start)<br>3. Highest and lowest spending periods<br>4. Delay between buying and recording (same hour, same day, next day, 2 to 3 days, 4 or more days)<br>5. Changes in shopping times<br>Error cases:<br>- Expenses with no purchase time are not given a guessed time |

**FR-ANLY-005: Spending and prices**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the spending and price statistics listed in Section 13.2 E. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.2 E |
| Acceptance criteria | 1. Total and average spending<br>2. Share of each category<br>3. Most and least costly categories<br>4. Average monthly Ration spending per active user<br>5. Comparisons between places<br>6. Month-by-month and year-by-year changes<br>7. Price rises for products with comparable units<br>Error cases:<br>- Products without comparable units are left out of price rises |

**FR-ANLY-006: Shopping habits**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show the shopping habit statistics listed in Section 13.2 F. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.2 F |
| Acceptance criteria | 1. Products often bought together on one receipt<br>2. Typical number of items and spending per visit<br>3. Usual days between repeat purchases<br>4. How often people shop, shown as group shares<br>5. Differences between areas<br>6. How category shares move together over months<br>7. Which entry method people use most<br>8. Changes in preferences over time<br>Error cases:<br>- Habits are shown for groups only |

**FR-ANLY-007: Chart information**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show every chart or table with a summary, filters and period, and data coverage, using ranked bars, trend lines, heat maps, comparison tables, pair tables and progress bars. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.4 |
| Acceptance criteria | 1. A privacy note appears when something is hidden<br>Error cases:<br>- A hidden value is never shown as 0 |

**FR-ANLY-008: Custom Explorer**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow an Admin to build reports from the fixed measures, groups, filters and comparisons in Section 13.3. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.3 |
| Acceptance criteria | 1. Measure: Purchase count, number of shoppers (rounded), total spend, average spend, median spend, average price per unit, average quantity, discount rate, percentage change, bought-together count and share<br>2. Group by: Month, week, weekday, hour block, delay group, city, area, store, store type, category, product type, product, brand, entry method<br>3. Filter: Dates, city or area, store, product or product type, brand, category, shopping frequency, entry method<br>4. Compare: Area with area, period with period, store with store, brand with brand<br>5. Filter sets can be saved<br>Error cases:<br>- Free database queries cannot be typed<br>- Very narrow filters are blocked |

**FR-ANLY-009: Report export**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow an Admin to export Custom Explorer results as CSV or PDF. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 13.3 |
| Acceptance criteria | 1. The export follows the same privacy rules as the screen<br>Error cases:<br>- A hidden value stays hidden in the export |

### 2.13 PRIV: Privacy

**FR-PRIV-001: No personal access for Admins**

| Field | Content |
| :--- | :--- |
| Statement | The system shall prevent an Admin from reaching any User's personal records. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 3.2, 14 |
| Acceptance criteria | 1. Admin logins get 403 Forbidden from all personal user services<br>2. Statistics come only from separate anonymous tables using an account that cannot read personal tables<br>Error cases:<br>- An Admin cannot search for a person, log in as a User or run queries on personal data |

**FR-PRIV-002: Minimum group size**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show a number only if it comes from at least 10 different users and 20 purchases. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 14 |
| Acceptance criteria | 1. Every chart, report and export passes through one privacy service<br>Error cases:<br>- A smaller group is hidden with a note, never shown as 0 |

**FR-PRIV-003: Protection from working out hidden values**

| Field | Content |
| :--- | :--- |
| Statement | The system shall hide a second row when a total would reveal a hidden row, and round small counts to the nearest 5. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 14 |
| Acceptance criteria | 1. Area reports cover at least 7 days<br>2. Rare product or brand reports by area cover at least 30 days<br>Error cases:<br>- A shorter period or very narrow filter is blocked |

**FR-PRIV-004: Anonymous statistics data**

| Field | Content |
| :--- | :--- |
| Statement | The system shall remove names, emails, user IDs, free text and photos from statistics. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 14 |
| Acceptance criteria | 1. Only clean shared list names, city, neighbourhood and 3-hour blocks are used<br>2. A changing one-way code is used only to count different users<br>Error cases:<br>- No GPS, street address or exact time enters admin tables |

**FR-PRIV-005: Deleted data leaves statistics**

| Field | Content |
| :--- | :--- |
| Statement | The system shall remove deleted expenses and accounts from statistics within 24 hours. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 14 |
| Acceptance criteria | 1. Figures no longer include the deleted data after 24 hours<br>Error cases:<br>- TO BE DECIDED: how is a failed removal detected and retried? |

**FR-PRIV-006: Outside services**

| Field | Content |
| :--- | :--- |
| Statement | The system shall send outside OCR, voice and AI services only the data they need and tell the User before first use. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. The notice appears before the first use of each service<br>Error cases:<br>- TO BE DECIDED: what happens if the User does not accept the notice? |

## 3. Non-functional Requirements

Speed, load, usability and accuracy figures are targets, not measured results.

### 3.1 SEC: Security and privacy

**NFR-SEC-001: Password storage and length**

| Field | Content |
| :--- | :--- |
| Statement | The system shall store passwords only as hashes and accept 12 to 64 characters. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. No readable password is stored<br>Error cases:<br>- Shorter or longer passwords are rejected |

**NFR-SEC-002: User session limits**

| Field | Content |
| :--- | :--- |
| Statement | The system shall log a User out after 30 minutes of no use or 24 hours of active use. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. A new login is needed afterwards<br>Error cases:<br>- Requests from an ended session are refused |

**NFR-SEC-003: Login protection**

| Field | Content |
| :--- | :--- |
| Statement | The system shall slow down login after 5 wrong tries in 15 minutes. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. The delay applies from the limit onwards<br>Error cases:<br>- Messages do not reveal whether an email exists |

**NFR-SEC-004: Data in transit, code and logs**

| Field | Content |
| :--- | :--- |
| Statement | The system shall encrypt internet traffic with TLS and keep passwords, secret keys and private amounts out of app code and normal logs. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Checks of traffic, code and logs find none exposed<br>Error cases:<br>- Unencrypted requests are not accepted |

**NFR-SEC-005: Upload and isolation safety**

| Field | Content |
| :--- | :--- |
| Statement | The system shall reject fake or oversized images before scanning and stop any User from reaching another User's data. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Receipt text cannot make the AI reveal another User's data<br>Error cases:<br>- Attempts are refused with no data returned |

**NFR-SEC-006: Admin session and query limits**

| Field | Content |
| :--- | :--- |
| Statement | The system shall require a stronger Admin password and two-step login, log an Admin out after 15 minutes of no use and limit the number of queries. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 14, 16 |
| Acceptance criteria | 1. Each control is tested<br>Error cases:<br>- TO BE DECIDED: what are the query limit and the password rules? |

### 3.2 PERF: Speed and load

**NFR-PERF-001: Response time**

| Field | Content |
| :--- | :--- |
| Statement | The system shall respond to normal taps within 1 second and load search and home within 3 seconds in at least 19 of 20 tries. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Targets are measured with 10 accounts of 1,000 expenses each, used together<br>Error cases:<br>- A slow or failed load does not lose saved records |

**NFR-PERF-002: Outside service feedback**

| Field | Content |
| :--- | :--- |
| Statement | The system shall show a loading sign within 1 second for scanning and the assistant and stop with retry at 60 seconds. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Both limits are met in timed tests<br>Error cases:<br>- No endless loading sign remains |

**NFR-PERF-003: Admin chart summaries**

| Field | Content |
| :--- | :--- |
| Statement | The system shall prepare Admin chart summaries in advance and refresh them at least once a day. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Charts read the prepared summaries<br>Error cases:<br>- TO BE DECIDED: what is shown if a refresh fails? |

**NFR-PERF-004: Receipt reading accuracy**

| Field | Content |
| :--- | :--- |
| Statement | The system shall correctly read at least 85% of final totals and 70% of item lines on 20 clear English printed receipts. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Measured before User edits<br>Error cases:<br>- Unsure values are marked for review |

### 3.3 USAB: Ease of use

**NFR-USAB-001: Task completion**

| Field | Content |
| :--- | :--- |
| Statement | The system shall let at least 4 of 5 test users finish manual entry, receipt fixing and search without help. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. All three tasks are tested<br>Error cases:<br>- Failed tasks are recorded as findings |

**NFR-USAB-002: Screen size and text**

| Field | Content |
| :--- | :--- |
| Statement | The system shall work at 360px width with 150% text size and no sideways scrolling. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. All User app screens pass this check<br>Error cases:<br>- No text or button is cut off |

### 3.4 COMP: Device support

**NFR-COMP-001: Devices**

| Field | Content |
| :--- | :--- |
| Statement | The system shall work on Android 11 or newer with 4 GB RAM. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Main flows are tested on such a device<br>Error cases:<br>- TO BE DECIDED: what is shown on older Android versions? |

**NFR-COMP-002: Replaceable services**

| Field | Content |
| :--- | :--- |
| Statement | The system shall allow OCR, voice, AI and storage services to be swapped without rebuilding the app. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Each service is used through its own interface<br>Error cases:<br>- A failed service does not break unrelated features |

### 3.5 REL: Correct data and recovery

**NFR-REL-001: Safe failure and retry**

| Field | Content |
| :--- | :--- |
| Statement | The system shall keep saved records safe when internet or an outside service fails. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. A retry creates no duplicate<br>Error cases:<br>- An expense is saved completely or not at all |

**NFR-REL-002: Deletion timing**

| Field | Content |
| :--- | :--- |
| Statement | The system shall hide a deleted item at once, erase live data and photos within 24 hours and expire backups within 30 days. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Each time limit is checked<br>Error cases:<br>- A failed erasure must not make the item visible again |

**NFR-REL-003: Assistant calculation accuracy**

| Field | Content |
| :--- | :--- |
| Statement | The system shall give 100% correct calculations on fixed AI test questions. |
| Priority | Must Have |
| Source | `APP_OVERVIEW.md`, Section 16 |
| Acceptance criteria | 1. Each question is repeated 3 times<br>Error cases:<br>- Any wrong result counts as a failure |

## 4. Software Development Process Model

### 4.1 Proposed model

**Proposed:** the Incremental model. The product is built in parts (increments). Each increment is designed, built and tested, then added to the parts before it. The team has not yet approved this choice.

### 4.2 Justification

| Factor | Reason |
| :--- | :--- |
| Requirement stability | The overview fixes the Version 1 features. Some questions and technology choices are still open, so each increment can settle the ones it needs. |
| Two semesters | Work can be checked at the end of each increment instead of only at the end. |
| Four students | A small team can share out the work inside one increment at a time. |
| Scope risk | Version 1 is large. Core features come first. If time runs short, the team agrees what to move, starting from Step 6 and working backwards. |
| Supervisor feedback | An increment gives the supervisor something to review. TO BE DECIDED: what feedback has the supervisor given on the process model? |
| Technical complexity | Receipt reading, the Personal Money Assistant and privacy protection are added on top of accounts and data already built. |

A single-pass Waterfall model would leave most testing until late. That is a high risk for a product of this size.

### 4.3 Increments

| Increment | Build step (`APP_OVERVIEW.md`, Section 20) | Main requirement areas |
| :--- | :--- | :--- |
| 1 | Accounts, roles, consent, data structure, catalogues, bookkeeping | AUTH, CAT, COA |
| 2 | Five entry methods, review screen, history, search, Product Ledger | ENTRY, OCR, LEDGER, PRICE |
| 3 | Budgets, upcoming bills, Personal Money Assistant | BUD, BILL, AI |
| 4 | Admin login, activity log, privacy service, main dashboard, catalogue and account screens | ADMIN, PRIV, ANLY |
| 5 | Custom Explorer, comparisons, exports | ANLY |
| 6 | Advanced insights: bought together, repeat cycles, seasons, price rises by area | ANLY |


## 5. Open Questions

| Where | Question |
| :--- | :--- |
| FR-AUTH-003 | TO BE DECIDED: can an unverified User log in, and how long does the verification link stay valid? |
| FR-AUTH-004 | TO BE DECIDED: what does a suspended User see at log in? |
| FR-AUTH-006 | TO BE DECIDED: what are the rules for an empty or very long display name? |
| FR-AUTH-008 | TO BE DECIDED: how does the User confirm account deletion? |
| FR-AUTH-011 | TO BE DECIDED: how is identity checked for a web request? |
| FR-CAT-001 | TO BE DECIDED: if no category can be suggested, is Other used or must the User choose? |
| FR-CAT-002 | TO BE DECIDED: what happens to saved expenses if the Admin removes or changes a category? |
| FR-LEDGER-002 | TO BE DECIDED: how is a range where the lowest is above the highest handled? |
| FR-BUD-001 | TO BE DECIDED: are zero budgets allowed, and must category budgets fit inside the overall budget? |
| FR-BUD-004 | TO BE DECIDED: what is shown when no budget is set? |
| FR-BILL-001 | TO BE DECIDED: can a new bill have a past due date? |
| FR-ADMIN-001 | TO BE DECIDED: what are the Admin password rules and the second step? |
| FR-ADMIN-002 | TO BE DECIDED: may a list entry that is in use be removed? |
| FR-PRIV-005 | TO BE DECIDED: how is a failed removal detected and retried? |
| FR-PRIV-006 | TO BE DECIDED: what happens if the User does not accept the notice? |
| NFR-SEC-006 | TO BE DECIDED: what are the query limit and the password rules? |
| NFR-PERF-003 | TO BE DECIDED: what is shown if a refresh fails? |
| NFR-COMP-001 | TO BE DECIDED: what is shown on older Android versions? |
| Section 4 | TO BE DECIDED: what feedback has the supervisor given on the process model? |
| FR-ADMIN-006 | TO BE DECIDED: which use case covers raising privacy limits? |
