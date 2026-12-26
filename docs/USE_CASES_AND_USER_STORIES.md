
# DailyKhata: Use Cases and User Stories

| Field | Details |
| :--- | :--- |
| Version | 0.1 |
| Date | 26 December 2026 |
| Status | Draft |
| Authors | Khadijah Zahoor |

## 1. Use Cases and Diagrams

### 1.1 Introduction

This section defines the 23 use cases for DailyKhata, covering the User Android app and the Admin Dashboard.

All use cases follow the pre-locked IDs defined in `guide/TEAM_PLAN.md` and the product scope defined in `guide/APP_OVERVIEW.md`.

The use cases are divided into four groups:

- Account
- Expense entry
- Tracking and help
- Admin

Functional requirement links will be completed during the final integration.

### 1.2 Actors

| Actor | Responsibility |
| :--- | :--- |
| User | Records and manages personal expenses, budgets, Upcoming bills and product price history. |
| Admin | Manages shared lists, account status, anonymous group statistics and platform health. |
| OCR service | Extracts printed text from receipt images. |
| Voice-to-text service | Converts spoken expense descriptions into editable text. |
| AI service | Supports the Personal Money Assistant. |
| Email service (Proposed) | Supports email verification and password reset. |

### 1.3 Account Use Cases

#### UC-001: Register with consent

**Source:** `guide/APP_OVERVIEW.md`, Sections 4.1, 4.2 and 16

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** Email service (Proposed)

**Trigger:** The User chooses to register for a DailyKhata account.

**Pre-conditions:**

- The User has access to the registration screen.
- The User has an email address.

**Main success scenario:**

1. The User enters a display name, email and password.
2. DailyKhata displays the privacy policy.
3. DailyKhata displays a separate notice explaining what data is used, why, what is never shown to Admins and how account deletion removes the data.
4. The User reads the information and taps **I agree**.
5. DailyKhata creates the account and records the consent date and policy version.
6. DailyKhata sends an email verification message.
7. The User verifies the email address.
8. The User proceeds to log in.

**Alternative and error flows:**

- Passwords must contain 12 to 64 characters. Invalid registration details must be corrected.
- If the User does not agree, no account is created.
- Anonymous group statistics are always enabled. No opt-out switch is provided.
- Installing the app does not count as consent.
- If the privacy policy changes significantly, the User is asked to agree again.

**Post-conditions:**

- The User account is created and the email address is verified.
- The consent date and policy version are recorded.

#### UC-002: Log in and log out

**Source:** `guide/APP_OVERVIEW.md`, Sections 4.1 and 16

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to log in or log out.

**Pre-conditions:**

- The User has a registered account.
- The User has verified their email address.

**Main success scenario:**

1. The User opens the login screen.
2. The User enters their email and password.
3. DailyKhata validates the login credentials.
4. DailyKhata grants access to the User's own account.
5. The User accesses the home screen.

**Alternative and error flows:**

- For logout, an authenticated User selects log out; DailyKhata ends the session and returns to the login screen.
- If the credentials are incorrect, DailyKhata displays an error without revealing whether the email exists.
- After 5 failed login attempts in 15 minutes, DailyKhata slows down further login attempts.
- If the User forgets their password, they can reset it through UC-003.
- DailyKhata automatically logs out the User after 30 minutes of inactivity or 24 hours of active use.
- If the internet connection fails, login cannot be completed.

**Post-conditions:**

- After successful login, the User can access their own account.
- After logout, the session is ended.
- Other Users' private data remains inaccessible.

#### UC-003: Manage account

**Source:** `guide/APP_OVERVIEW.md`, Section 4.3

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** Email service (Proposed)

**Trigger:** The User chooses to manage their account details or reset a forgotten password.

**Pre-conditions:**

- The User has a registered account.
- The User is logged in for account management.
- Password reset can be requested without an active session.

**Main success scenario:**

1. The User opens the account screen.
2. DailyKhata displays the available account settings.
3. The User selects the setting they want to change.
4. The User updates their display name, default summary month, password, home city or area.
5. DailyKhata validates the updated information.
6. The User confirms the changes.
7. DailyKhata saves the updated account settings.

**Alternative and error flows:**

- If the User forgets their password, they request a password reset by email.
- DailyKhata sends a password reset message through the email service.
- The User follows the reset process and sets a new password.
- Passwords must contain 12 to 64 characters.
- Home city and area are optional account fields.
- Street addresses are not collected.
- If validation fails, DailyKhata displays an error and does not save the invalid changes.
- If the User chooses to delete their account, UC-004 is initiated.

**Post-conditions:**

- Valid account changes are saved.
- Unchanged account information remains intact.
- The User can access the account using the updated password after a successful password change or reset.

#### UC-004: Delete account

**Source:** `guide/APP_OVERVIEW.md`, Sections 4.3 and 16

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to delete their DailyKhata account.

**Pre-conditions:**

- The User has an existing DailyKhata account.
- The User can access the account deletion option in the app or request deletion through the web page.

**Main success scenario:**

1. The User opens the account deletion option.
2. The User requests deletion of the whole account.
3. DailyKhata processes the deletion request.
4. DailyKhata hides the deleted data immediately.
5. DailyKhata erases live data and photos within 24 hours.
6. DailyKhata removes the deleted account's contributions from Admin statistics within 24 hours.
7. Related backups expire within 30 days.

**Alternative and error flows:**

- The User can request account deletion through the designated web page.
- If the deletion request cannot be completed, DailyKhata informs the User of the failure.
- TO BE DECIDED: What identity verification process is required for account deletion requests submitted through the web page?

**Post-conditions:**

- The deleted account and its personal records are no longer accessible.
- Live data and photos are erased within the specified retention period.
- Deleted account data is removed from Admin statistics.
- Related backups expire within 30 days.

### 1.4 Expense Entry Use Cases

#### UC-005: Add expense manually

**Source:** `guide/APP_OVERVIEW.md`, Sections 5, 5.1 and 6

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to add an expense manually.

**Pre-conditions:**

- The User is logged in.
- The manual expense entry form is accessible.

**Main success scenario:**

1. The User selects manual expense entry.
2. DailyKhata displays the expense entry form.
3. The User enters the amount, short description and purchase date.
4. The User selects Cash or Bank/Card as the payment method.
5. DailyKhata suggests an expense category.
6. DailyKhata validates the entered information.
7. DailyKhata creates a Draft.
8. UC-009 is included to review and save the Draft.

**Alternative and error flows:**

- If the amount is zero or negative, DailyKhata rejects the amount.
- If the amount contains more than two decimal places, DailyKhata displays a validation error.
- If the purchase date is in the future, DailyKhata rejects the date.
- Cash is selected by default.
- The User can change the suggested category.
- If the User discards the Draft, no expense is saved.

**Post-conditions:**

- The expense is saved only after successful completion of UC-009.
- The expense belongs to the month of its purchase date.

**Relationship:** Includes UC-009.

#### UC-006: Add by quick text

**Source:** `guide/APP_OVERVIEW.md`, Sections 5, 5.1 and 6

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to record an expense using a short text description.

**Pre-conditions:**

- The User is logged in.
- The quick text entry option is accessible.

**Main success scenario:**

1. The User selects quick text entry.
2. The User enters a short description, such as "Rickshaw 350 rupees".
3. DailyKhata extracts the available expense details from the text.
4. DailyKhata interprets relative dates using Pakistan time.
5. DailyKhata suggests an expense category.
6. DailyKhata creates a Draft containing the extracted details.
7. UC-009 is included to review and save the Draft.

**Alternative and error flows:**

- If the text contains incomplete or unclear information, the User completes or corrects the Draft.
- If the amount is zero or negative, DailyKhata rejects it.
- If the purchase date is in the future, DailyKhata rejects it.
- The User can change the suggested category and payment method.
- If the User discards the Draft, no expense is saved.

**Post-conditions:**

- The confirmed expense is saved only through UC-009.
- The expense is assigned to the month of its purchase date.

**Relationship:** Includes UC-009.

#### UC-007: Add by voice

**Source:** `guide/APP_OVERVIEW.md`, Sections 5, 5.1 and 6

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** Voice-to-text service

**Trigger:** The User chooses to record an expense by speaking.

**Pre-conditions:**

- The User is logged in.
- The voice entry option is accessible.

**Main success scenario:**

1. The User selects voice entry.
2. Before the first use of an external voice service, DailyKhata informs the User about the service.
3. The User speaks a short expense description.
4. The voice-to-text service converts the spoken description into text.
5. DailyKhata displays the converted text.
6. The User reviews and corrects the text if necessary.
7. DailyKhata extracts the expense details and suggests a category.
8. DailyKhata creates a Draft.
9. UC-009 is included to review and save the Draft.

**Alternative and error flows:**

- If the spoken words are recognised incorrectly, the User edits the converted text.
- If required information is missing, the User completes the Draft.
- If the voice service fails, DailyKhata informs the User of the failure.
- The User can use quick text or manual entry instead.
- Invalid amounts and future purchase dates are rejected.
- If the User discards the Draft, no expense is saved.

**Post-conditions:**

- The converted expense details are available for review.
- The expense is saved only after successful completion of UC-009.
- Existing saved records remain unchanged if the voice service fails.

**Relationship:** Includes UC-009.

#### UC-008: Scan receipt

**Source:** `guide/APP_OVERVIEW.md`, Sections 5, 5.2, 5.3 and 6

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** OCR service

**Trigger:** The User chooses to record an expense from a receipt image.

**Pre-conditions:**

- The User is logged in.
- The User has a receipt to photograph or an existing receipt image.
- An internet connection is available.

**Main success scenario:**

1. The User selects receipt scanning.
2. Before the first use of an external OCR service, DailyKhata informs the User about the service.
3. The User takes a receipt photo or uploads an existing image.
4. DailyKhata validates the image type and size.
5. DailyKhata displays a loading message.
6. The OCR service extracts printed text from the receipt.
7. DailyKhata retains the original extracted text without modification.
8. DailyKhata identifies the store name, store area, date, time, items, quantities, units, unit prices, item discounts, line totals and bill total.
9. DailyKhata marks uncertain values.
10. DailyKhata suggests a category for the bill and each item.
11. DailyKhata creates a Draft containing the extracted information.
12. UC-009 is included to review and save the Draft.

**Alternative and error flows:**

- If the image is not JPEG or PNG, DailyKhata rejects the file.
- If the image exceeds 10 MB, DailyKhata rejects the file.
- Fake or invalid image files are rejected before scanning.
- If scanning fails or exceeds 60 seconds, the User can retry or enter the expense manually.
- If extracted values are incorrect or uncertain, the User corrects them during Draft review.
- If the internet connection fails, DailyKhata displays an error without damaging existing saved records.
- Retrying a failed operation must not create duplicate expenses.
- Recognition of printed Urdu receipts is not guaranteed.
- If the User discards the Draft, no expense is saved.

**Post-conditions:**

- The extracted receipt information is available in a Draft.
- The original extracted text remains unchanged.
- The expense is saved only after successful completion of UC-009.

**Relationship:** Includes UC-009.

#### UC-009: Review and save draft

**Source:** `guide/APP_OVERVIEW.md`, Sections 5, 5.1, 5.2, 5.3, 6, 9 and 15

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** A Draft is created through one of the five expense entry methods.

**Pre-conditions:**

- The User is logged in.
- An unsaved Draft exists.

**Main success scenario:**

1. DailyKhata displays the Draft review screen.
2. The User reviews the expense amount, description, purchase date, payment method and category.
3. For receipt-based expenses, the User reviews the extracted receipt details and individual items.
4. The User corrects uncertain or incorrect values.
5. The User confirms or changes the suggested categories.
6. The User adds or removes receipt items if necessary.
7. DailyKhata validates the expense amount and purchase date.
8. For receipt-based expenses, DailyKhata checks that the items, tax, service charges, rounding and adjustments equal the final bill total exactly.
9. DailyKhata checks for a possible duplicate expense using the store, date and total.
10. The User taps **Save**.
11. DailyKhata records the expense using balanced double-entry bookkeeping.
12. DailyKhata assigns the expense to the month of its purchase date.
13. DailyKhata updates the relevant expense records, spending summaries and Product Ledger information.

**Alternative and error flows:**

- If the amount is zero or negative, DailyKhata prevents saving until the amount is corrected.
- If the amount has more than two decimal places, DailyKhata displays a validation error.
- If the purchase date is in the future, DailyKhata prevents saving until the date is corrected.
- If the receipt totals do not match, the User corrects the Draft before saving.
- Item discounts are recorded against their respective items.
- A whole-bill discount is distributed proportionally across the items according to their prices. Any leftover paisa is assigned to the largest item.
- Tax and service charges are recorded separately and excluded from product price history.
- Each expense has one payment method: Cash (default) or Bank/Card. These are labels only; no bank connection or balance is provided.
- Brand, store, area, pack size and time are not mandatory. Missing values are shown as "Not recorded". Optional home area only suggests a location; its source is saved.
- Partly paid bills are not supported.
- If an expense has the same store, date and total as an existing expense, DailyKhata displays a possible duplicate warning. The User can still choose to save.
- If spending reaches 80% of the applicable budget, DailyKhata displays a warning.
- If spending reaches 100% of the applicable budget, DailyKhata displays an alert.
- Budget warnings and alerts do not prevent saving.
- If saving fails because of bad internet or a system error, existing saved records remain unchanged and retrying must not create duplicate expenses.
- If the User discards the Draft, no expense is saved.

**Post-conditions:**

- A valid and confirmed expense is saved.
- The associated bookkeeping entries are balanced.
- Product records link to category-level accounts rather than separate accounts for individual products.
- Relevant spending summaries and product price history reflect the saved expense.
- Account codes, debits, credits and journals remain hidden from the User.

**Relationship:** Included by UC-005, UC-006, UC-007, UC-008 and UC-015.

### 1.5 Tracking and Help Use Cases

#### UC-010: View home, history and search

**Source:** `guide/APP_OVERVIEW.md`, Section 8

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User opens the home screen, expense history or search.

**Pre-conditions:**

- The User is logged in.

**Main success scenario:**

1. The User opens the home screen.
2. DailyKhata displays the current month's spending total, category totals, number of expenses, budget status and Upcoming bills.
3. The User opens the expense history.
4. DailyKhata displays expenses from newest to oldest purchase date.
5. Expenses with the same purchase date are displayed in a fixed order.
6. The User enters a search term or selects filters.
7. DailyKhata filters expenses by date range, category, store, item words or price range.
8. DailyKhata displays the matching expenses.
9. The User selects an expense to view its details.

**Alternative and error flows:**

- If no expenses exist, DailyKhata displays an empty history state.
- If no expenses match the selected filters, DailyKhata displays an empty search result.
- Category filters include individual items inside receipts.
- Category totals use receipt items without counting the bill total again.
- If loading fails, DailyKhata displays an error without changing saved records.

**Post-conditions:**

- The User can view their own spending information.
- Search results reflect the selected filters.
- No saved expense is modified.


#### UC-011: Edit or delete expense

**Source:** `guide/APP_OVERVIEW.md`, Sections 8 and 16

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to edit or delete a saved expense.

**Pre-conditions:**

- The User is logged in.
- The selected expense exists.
- The expense belongs to the User.

**Main success scenario:**

1. The User opens the expense history.
2. The User selects a saved expense.
3. The User selects the edit option.
4. DailyKhata displays the existing expense details.
5. The User modifies the required information.
6. DailyKhata validates the updated information.
7. DailyKhata checks whether the expense has changed elsewhere.
8. The User saves the updated expense.
9. DailyKhata updates spending totals, bookkeeping, budgets, Product Ledger and price history.

**Alternative and error flows:**

- If the User selects delete instead of edit, DailyKhata requests confirmation.
- If the User confirms deletion, DailyKhata hides the expense immediately.
- DailyKhata updates all affected totals, bookkeeping, budgets, Product Ledger and price history.
- If the User cancels deletion, the expense remains unchanged.
- If the expense has been changed elsewhere, DailyKhata displays an edit conflict warning before saving.
- Invalid amounts and future purchase dates are rejected.
- If saving fails, existing saved records are not destroyed.
- Deleted live data and photos are erased within 24 hours.
- Deleted expense contributions are removed from Admin statistics within 24 hours.
- Related backups expire within 30 days.

**Post-conditions:**

- The expense is updated or deleted according to the User's confirmed action.
- All affected spending records and calculations are updated.
- Bookkeeping remains balanced.
- Deleted expenses are no longer visible to the User.


#### UC-012: View Product Ledger

**Source:** `guide/APP_OVERVIEW.md`, Sections 7.1, 7.2, 7.3 and 15

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to view the purchase and price history of a product.

**Pre-conditions:**

- The User is logged in.
- The Product Ledger screen is accessible.

**Main success scenario:**

1. The User opens the Product Ledger.
2. DailyKhata displays products recorded in the User's purchase history.
3. The User selects a product.
4. DailyKhata retrieves the past purchases of the selected product.
5. DailyKhata displays the purchase dates, stores and recorded prices.
6. DailyKhata uses prices after discounts for price history.
7. Where units are known and convertible, DailyKhata compares different pack sizes using the price per unit.
8. The User reviews the product's purchase and price history over time.

**Alternative and error flows:**

- If no purchase history exists, DailyKhata displays that no product records are available.
- Missing brand, store, area, pack size or time is shown as "Not recorded" rather than guessed.
- If the pack size is missing, DailyKhata indicates that the size is unknown.
- If the quantity is unknown, DailyKhata does not assume a quantity of 1.
- If units are unknown or cannot be converted, DailyKhata does not perform a unit-price comparison.
- Different brands and pack sizes are not merged into the same exact product.
- Tax and service charges are excluded from product price history.
- Original receipt text remains separate from the cleaned product name.

**Post-conditions:**

- The User can view the available product purchase history.
- Price comparisons use valid and comparable information.
- No purchase records are modified.


#### UC-013: Manage budgets

**Source:** `guide/APP_OVERVIEW.md`, Sections 9 and 10

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to create, change, delete or view a monthly budget.

**Pre-conditions:**

- The User is logged in.
- The budget screen is accessible.

**Main success scenario:**

1. The User opens the budget screen.
2. The User selects an overall monthly budget or a category budget.
3. The User enters the budget amount.
4. DailyKhata saves the budget.
5. DailyKhata calculates the amount spent, amount left and percentage used.
6. DailyKhata identifies unpaid bills due in the current month and older overdue bills.
7. DailyKhata calculates Available to spend using the following formula:

   Available to spend = Budget - Spent this month - Unpaid bills

8. For the overall budget, DailyKhata subtracts all applicable unpaid bills.
9. For a category budget, DailyKhata subtracts only applicable unpaid bills belonging to that category.
10. DailyKhata displays the budget status and Available to spend.

**Alternative and error flows:**

- The User can change or delete an existing overall monthly budget.
- The User can set budgets for individual categories.
- When spending reaches 80% of the budget, DailyKhata displays an in-app warning.
- When spending reaches 100% of the budget, DailyKhata displays a budget exceeded alert.
- Budget warnings and alerts do not prevent the User from saving expenses.
- If Available to spend is negative, DailyKhata displays "Over by Rs. X".
- Bills due after the current month are excluded from the current month's Available to spend calculation.
- If no budget is set, DailyKhata cannot calculate Available to spend against that budget.

**Post-conditions:**

- The selected budget is recorded or updated.
- Budget status reflects the relevant saved expenses.
- Available to spend accounts for applicable unpaid bills.
- Expense entry remains available regardless of budget status.


#### UC-014: Manage upcoming bills

**Source:** `guide/APP_OVERVIEW.md`, Sections 10 and 11

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User chooses to record, edit, delete or view an Upcoming bill.

**Pre-conditions:**

- The User is logged in.
- The Upcoming bills screen is accessible.

**Main success scenario:**

1. The User opens the Upcoming bills screen.
2. The User selects the option to add a bill.
3. The User enters the bill name, expected amount, due date and category.
4. DailyKhata records the future one-time bill as unpaid.
5. DailyKhata displays the bill in the Upcoming bills screen.
6. DailyKhata updates Available to spend if the bill is due in the current month.
7. DailyKhata monitors the due date.
8. If the due date passes while the bill remains unpaid, DailyKhata marks it as overdue.

**Alternative and error flows:**

- The User can edit an existing unpaid bill.
- The User can delete an existing unpaid bill.
- Editing or deleting an unpaid bill updates the applicable Available to spend calculation.
- An unpaid bill is not recorded as an expense.
- Unpaid bills do not appear in expense history, spending totals or bookkeeping.
- DailyKhata does not automatically mark bills as paid.
- Repeating bills are not supported.
- If the User selects Mark as paid, UC-015 is initiated.

**Post-conditions:**

- The Upcoming bill is recorded, updated or deleted according to the User's action.
- Applicable unpaid bills are reflected in Available to spend.
- No expense or bookkeeping entry is created for an unpaid bill.


#### UC-015: Mark bill as paid

**Source:** `guide/APP_OVERVIEW.md`, Sections 5 and 11

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** None

**Trigger:** The User selects Mark as paid for an unpaid bill.

**Pre-conditions:**

- The User is logged in.
- The selected bill exists and is unpaid.

**Main success scenario:**

1. The User opens the Upcoming bills screen.
2. The User selects an unpaid bill.
3. The User taps **Mark as paid**.
4. DailyKhata creates a Draft expense using the bill information.
5. The User checks the actual amount paid, payment date and payment method.
6. UC-009 is included to review and save the Draft.
7. After the expense is successfully saved, DailyKhata marks the bill as paid.
8. DailyKhata records the expense against the actual payment date.
9. DailyKhata updates spending totals, bookkeeping, budget status and Available to spend.
10. DailyKhata removes the paid bill from the applicable unpaid bill calculation.

**Alternative and error flows:**

- If the actual amount differs from the expected amount, the User corrects the Draft.
- If the payment date is in the future, DailyKhata rejects the date.
- If the actual expense amount is zero or negative, DailyKhata rejects the amount.
- Partly paid bills are not supported.
- If the User discards the Draft, the bill remains unpaid.
- If saving fails, the bill remains unpaid and no duplicate expense is created on retry.
- DailyKhata never marks a bill as paid automatically.

**Post-conditions:**

- The bill is marked as paid only after the expense is successfully saved.
- The expense is counted on its actual payment date.
- The paid bill is no longer included in unpaid bill calculations.
- The expense is not counted twice.

**Relationship:** Includes UC-009.


#### UC-016: Ask Personal Money Assistant

**Source:** `guide/APP_OVERVIEW.md`, Section 12

**FR:** [mapped at merge]

**Primary actor:** User

**Secondary actor:** AI service

**Trigger:** The User asks a question about their personal spending.

**Pre-conditions:**

- The User is logged in.
- An internet connection is available.
- The Personal Money Assistant is accessible.

**Main success scenario:**

1. The User opens the Personal Money Assistant.
2. Before the first use of an external AI service, DailyKhata informs the User about the service.
3. The User enters a question about their spending.
4. DailyKhata identifies the information required to answer the question. Supported questions cover past expenses and monthly totals, category and period comparisons, repeated or unusually high spending, budget status and unpaid bills, product, brand and pack-size price comparisons, and saving suggestions based on the User's own records.
5. DailyKhata retrieves only the relevant saved records belonging to the User.
6. The AI service processes the question using the necessary information.
7. DailyKhata presents the answer using the User's own saved records.
8. DailyKhata distinguishes facts, calculations and suggestions in the response.
9. The User can ask follow-up questions.
10. DailyKhata retains the chat history with the User's account.

**Alternative and error flows:**

- If the required records are missing, the Personal Money Assistant explains that insufficient data is available.
- The Personal Money Assistant does not invent amounts, purchases or statistics.
- If a percentage calculation has a zero starting value, the Personal Money Assistant does not divide by zero.
- If the User asks an unrelated question, the Personal Money Assistant does not answer it.
- Requests for stock, investment, tax or banking advice are not supported.
- Requests to add, change or delete expense records are not supported.
- Requests to move money are not supported.
- If the AI service fails or exceeds 60 seconds, DailyKhata provides a retry option.
- If the internet connection fails, DailyKhata displays an error.
- Receipt text or other input must not allow access to another User's private data.
- The User can delete their chat history.

**Post-conditions:**

- The User receives an answer based on available personal records, or an explanation of missing information.
- Chat history is retained until the User deletes it or deletes their account.
- No expense, budget, bill or other financial record is modified by the Personal Money Assistant.
- Other Users' private records remain inaccessible.

### 1.6 Admin Use Cases

#### UC-017: Log in as Admin

**Source:** `guide/APP_OVERVIEW.md`, Sections 3.2, 13, 14 and 16

**FR:** [mapped at merge]

**Primary actor:** Admin

**Secondary actor:** None

**Trigger:** The Admin attempts to access the Admin Dashboard.

**Pre-conditions:**

- The Admin has an authorised account created directly by the team. Admin self-registration is not available.
- The Admin Dashboard is accessible through its separate desktop website.

**Main success scenario:**

1. The Admin opens the Admin login page.
2. The Admin enters their login credentials.
3. DailyKhata validates the credentials and account role.
4. DailyKhata requires two-step authentication.
5. The Admin completes the authentication process.
6. DailyKhata creates an authenticated Admin session.
7. DailyKhata records the login in the Audit Log.
8. DailyKhata displays the Admin Dashboard.

**Alternative and error flows:**

- If the credentials are invalid, access is denied.
- If two-step authentication fails, access is denied.
- If the account does not have the Admin role, access to the Admin Dashboard is denied.
- Admin accounts require stronger passwords. TO BE DECIDED: What additional password rules apply to Admin accounts?
- Admin sessions expire after 15 minutes of inactivity.
- Admin requests to personal User services receive `403 Forbidden`.
- Admin queries are subject to rate limits.
- If authentication fails because of a connection error, no authenticated session is created.

**Post-conditions:**

- The Admin has access to authorised Admin features only.
- The login activity is recorded in the Audit Log.
- Individual User financial records remain inaccessible.


#### UC-018: View group statistics and platform health

**Source:** `guide/APP_OVERVIEW.md`, Sections 13.1, 13.2, 13.4, 14 and 16

**FR:** [mapped at merge]

**Primary actor:** Admin

**Secondary actor:** None

**Trigger:** The Admin chooses to view group analytics or platform health.

**Pre-conditions:**

- The Admin is authenticated.
- Anonymous statistics are available.
- The privacy service is operational.

**Main success scenario:**

1. The Admin opens the Admin Dashboard.
2. The Admin selects an analytics screen covering places, products and brands, stores, time, spending and prices, shopping habits or platform health. Platform health includes data completeness, scan corrections, uptime, errors, response time and API costs.
3. DailyKhata retrieves the relevant anonymous statistics from separate anonymous Admin tables using a database account that cannot read personal tables.
4. The Admin selects the available filters and time period.
5. DailyKhata processes the results through the privacy service.
6. DailyKhata displays the permitted group statistics using appropriate charts or tables.
7. DailyKhata displays a plain summary, selected filters, time period and data completeness information.
8. The Admin reviews the results.
9. DailyKhata records the relevant searches and filters in the Audit Log.

**Alternative and error flows:**

- Statistics are hidden when they do not satisfy the configured privacy thresholds.
- The default minimum group size is 10 different users and 20 purchases. The Admin can raise privacy limits but cannot lower the user threshold below 5 or disable privacy protection.
- Names, emails and User IDs are removed from statistics; a changing one-way code is used only to count distinct Users. Receipt text, notes, descriptions and photos never enter Admin tables. Only clean shared-list names are shown.
- Very narrow filter combinations are blocked.
- If a hidden value could be calculated by subtraction, DailyKhata hides an additional row.
- Small user and purchase counts are rounded to the nearest 5.
- Hidden statistics are labelled as hidden for privacy, not displayed as zero.
- Area reports must cover at least 7 days.
- Rare product or brand reports by area must cover at least 30 days.
- Only city, neighbourhood and 3-hour time blocks are available.
- If the privacy service is unavailable, unverified results are not displayed.
- Admin summaries are refreshed at least once a day.
- Synthetic demonstration data is clearly labelled "Synthetic Demo Mode".

**Post-conditions:**

- The Admin can view privacy-compliant group statistics and platform health information.
- Searches and filters are recorded in the Audit Log.
- Individual User identities and private records remain inaccessible.


#### UC-019: Build Custom Explorer report

**Source:** `guide/APP_OVERVIEW.md`, Sections 13.3, 13.4 and 14

**FR:** [mapped at merge]

**Primary actor:** Admin

**Secondary actor:** None

**Trigger:** The Admin chooses to create a custom analytics report.

**Pre-conditions:**

- The Admin is authenticated.
- The Custom Explorer is accessible.
- Anonymous statistics are available.

**Main success scenario:**

1. The Admin opens the Custom Explorer.
2. The Admin selects a measure from the permitted list.
3. The Admin selects a grouping option.
4. The Admin selects the required filters and date range.
5. The Admin selects a comparison option if required.
6. DailyKhata validates the selected report configuration.
7. DailyKhata retrieves the relevant anonymous statistics.
8. DailyKhata applies all privacy rules through the privacy service.
9. DailyKhata displays the permitted report results.
10. DailyKhata displays a plain summary, filters, time period, data completeness and privacy suppression information.
11. The Admin optionally saves the filter set for future use.
12. DailyKhata records the query and filters in the Audit Log.

**Alternative and error flows:**

- Free-form database queries are not permitted.
- Only predefined measures, grouping options, filters and comparisons are available.
- Filter combinations that are too narrow are blocked.
- Area reports covering fewer than 7 days are rejected.
- Rare product or brand reports by area covering fewer than 30 days are rejected.
- Results below the configured privacy thresholds are hidden.
- Additional rows are hidden when necessary to prevent identification through subtraction.
- Small user and purchase counts are rounded to the nearest 5.
- If insufficient data exists, DailyKhata indicates that the requested results are unavailable.
- If the privacy service fails, the report is not displayed.
- If the Admin chooses to export the report, UC-020 is initiated.

**Post-conditions:**

- A privacy-compliant report is displayed.
- The filter set is saved if requested.
- The report activity is recorded in the Audit Log.
- No personal User records are exposed.


#### UC-020: Export report

**Source:** `guide/APP_OVERVIEW.md`, Sections 13.3 and 14

**FR:** [mapped at merge]

**Primary actor:** Admin

**Secondary actor:** None

**Trigger:** The Admin chooses to export an analytics report.

**Pre-conditions:**

- The Admin is authenticated.
- An analytics report is available.
- The privacy service is operational.

**Main success scenario:**

1. The Admin selects the report to export.
2. The Admin chooses `CSV` or `PDF` as the export format.
3. DailyKhata retrieves the report configuration and results.
4. DailyKhata applies the privacy rules to the export.
5. DailyKhata excludes restricted and suppressed information.
6. DailyKhata generates the selected export file.
7. The Admin downloads the file.
8. DailyKhata records the export activity in the Audit Log.

**Alternative and error flows:**

- If the selected results do not satisfy the privacy rules, restricted values are suppressed.
- Suppressed values are not replaced with zero.
- If the privacy service is unavailable, the export is not generated.
- If file generation fails, DailyKhata displays an error.
- Personal User data, original receipt text, notes, descriptions and photos are excluded.
- Exporting a report cannot bypass the privacy restrictions applied to dashboard results.

**Post-conditions:**

- A privacy-compliant `CSV` or `PDF` report is generated.
- The export activity is recorded in the Audit Log.
- No private User information is disclosed.


#### UC-021: Manage shared lists

**Source:** `guide/APP_OVERVIEW.md`, Sections 3.2, 6, 13.1, 14 and 15

**FR:** [mapped at merge]

**Primary actor:** Admin

**Secondary actor:** None

**Trigger:** The Admin chooses to manage the shared catalogues.

**Pre-conditions:**

- The Admin is authenticated.
- The catalogue management screen is accessible.

**Main success scenario:**

1. The Admin opens the Catalogues screen.
2. DailyKhata displays the available shared lists.
3. The Admin selects a catalogue.
4. The Admin selects an available catalogue management action.
5. The Admin enters or updates the relevant catalogue information.
6. DailyKhata validates the changes.
7. The Admin confirms the action.
8. DailyKhata saves the valid catalogue changes.
9. DailyKhata records the action in the Audit Log.

**Alternative and error flows:**

- Shared lists include categories, Chart of Accounts (account templates), brands, product types, products, stores and areas.
- Alternative spellings can be maintained where supported by the catalogue.
- Invalid catalogue information is rejected.
- Catalogue changes must not break existing bookkeeping or historical purchase records.
- Original receipt text must remain unchanged.
- The Admin cannot access personal User records through catalogue management.
- If saving fails, existing catalogue records remain unchanged.

**Post-conditions:**

- Valid catalogue changes are saved.
- Existing purchase records and bookkeeping remain consistent.
- The catalogue action is recorded in the Audit Log.


#### UC-022: Manage account status

**Source:** `guide/APP_OVERVIEW.md`, Sections 3.2, 13.1, 14, 15 and 21

**FR:** [mapped at merge]

**Primary actor:** Admin

**Secondary actor:** None

**Trigger:** The Admin needs to manage a User account's status.

**Pre-conditions:**

- The Admin is authenticated.
- The Account Status screen is accessible.

**Main success scenario:**

1. The Admin opens the Account Status screen.
2. The Admin searches for an account using its email address.
3. DailyKhata retrieves permitted account status and join month information. City counts are available as group information.
4. The Admin selects the account status action.
5. The Admin changes the account status to active or suspended.
6. DailyKhata validates the requested action.
7. DailyKhata saves the updated account status.
8. DailyKhata records the account action in the Audit Log.

**Alternative and error flows:**

- Instead of changing status, the Admin can request a password reset link for the matched account. DailyKhata sends the link and records the action in the Audit Log without changing account status. The external Email service remains Proposed.
- If no matching account exists, DailyKhata displays an appropriate message.
- Email lookup is permitted only for account management actions.
- The Admin cannot view the User's expenses, receipts, budgets, Upcoming bills or chat history.
- The Admin cannot use the account lookup to identify individuals within anonymous statistics.
- If the requested action fails, the existing account status remains unchanged.
- Requests to personal User services are denied with `403 Forbidden`.

**Post-conditions:**

- The account status is updated or a password reset link is sent according to the authorised action.
- The account action is recorded in the Audit Log.
- The User's private financial records remain inaccessible to the Admin.


#### UC-023: View activity log

**Source:** `guide/APP_OVERVIEW.md`, Sections 3.2, 13.1, 14, 15 and 16

**FR:** [mapped at merge]

**Primary actor:** Admin

**Secondary actor:** None

**Trigger:** The Admin chooses to review recorded Admin activities.

**Pre-conditions:**

- The Admin is authenticated.
- The Audit Log screen is accessible.

**Main success scenario:**

1. The Admin opens the Audit Log screen.
2. DailyKhata retrieves the recorded Admin activities.
3. DailyKhata displays recorded logins, searches, filters, exports, catalogue changes and account actions.
4. The Admin reviews the recorded activities.
5. DailyKhata preserves the original Audit Log records.

**Alternative and error flows:**

- If no activities are available, DailyKhata displays an empty log state.
- If loading fails, DailyKhata displays an error without modifying the log.
- The Admin cannot edit or delete Audit Log records.
- Passwords, secret keys and private financial amounts are not included in normal logs.
- The Audit Log cannot be used to access personal User financial records.

**Post-conditions:**

- The Admin can review recorded administrative activities.
- Audit Log records remain unchanged.
- Administrative actions remain traceable.

### 1.7 UML Use Case Diagrams

The following four UML use case diagrams represent the functional scope of DailyKhata. Each diagram corresponds to a use case group defined in `guide/TEAM_PLAN.md`.

#### 1.7.1 Account Use Case Diagram

```plantuml
@startuml
title DailyKhata - Account Use Cases

left to right direction
skinparam packageStyle rectangle
skinparam shadowing false

actor "User" as User
actor "Email service\n(Proposed)" as Email

rectangle "DailyKhata - Account" {
    usecase "UC-001\nRegister with consent" as UC001
    usecase "UC-002\nLog in and log out" as UC002
    usecase "UC-003\nManage account" as UC003
    usecase "UC-004\nDelete account" as UC004
}

User -- UC001
User -- UC002
User -- UC003
User -- UC004

UC001 -- Email
UC003 -- Email

@enduml
```

![Account Use Case Diagram](diagrams/account-use-cases.svg)

**Figure 1: Account Use Case Diagram**

This diagram represents account registration, consent, authentication, account management and account deletion. The proposed Email service supports email verification and password reset.


#### 1.7.2 Expense Entry Use Case Diagram

```plantuml
@startuml
title DailyKhata - Expense Entry Use Cases

left to right direction
skinparam packageStyle rectangle
skinparam shadowing false

actor "User" as User
actor "Voice-to-text service" as Voice
actor "OCR service" as OCR

rectangle "DailyKhata - Expense Entry" {
    usecase "UC-005\nAdd expense manually" as UC005
    usecase "UC-006\nAdd by quick text" as UC006
    usecase "UC-007\nAdd by voice" as UC007
    usecase "UC-008\nScan receipt" as UC008
    usecase "UC-009\nReview and save draft" as UC009
}

User -- UC005
User -- UC006
User -- UC007
User -- UC008
User -- UC009

UC007 -- Voice
UC008 -- OCR

UC005 ..> UC009 : <<include>>
UC006 ..> UC009 : <<include>>
UC007 ..> UC009 : <<include>>
UC008 ..> UC009 : <<include>>

@enduml
```

![Expense Entry Use Case Diagram](diagrams/expense-entry-use-cases.svg)

**Figure 2: Expense Entry Use Case Diagram**

This diagram represents manual, quick text, voice and receipt-based expense entry. Every entry method includes UC-009 because an expense cannot be saved without User review and confirmation. The OCR service and Voice-to-text service support their respective entry methods.


#### 1.7.3 Tracking and Help Use Case Diagram

```plantuml
@startuml
title DailyKhata - Tracking and Help Use Cases

left to right direction
skinparam packageStyle rectangle
skinparam shadowing false

actor "User" as User
actor "AI service" as AI

rectangle "DailyKhata - Tracking and Help" {
    usecase "UC-010\nView home, history and search" as UC010
    usecase "UC-011\nEdit or delete expense" as UC011
    usecase "UC-012\nView Product Ledger" as UC012
    usecase "UC-013\nManage budgets" as UC013
    usecase "UC-014\nManage upcoming bills" as UC014
    usecase "UC-015\nMark bill as paid" as UC015
    usecase "UC-016\nAsk Personal Money Assistant" as UC016
    usecase "UC-009\nReview and save draft" as UC009
}

User -- UC010
User -- UC011
User -- UC012
User -- UC013
User -- UC014
User -- UC015
User -- UC016

UC015 ..> UC009 : <<include>>

UC016 -- AI

@enduml
```

![Tracking and Help Use Case Diagram](diagrams/tracking-and-help-use-cases.svg)

**Figure 3: Tracking and Help Use Case Diagram**

This diagram represents expense history, Product Ledger, budgets, Upcoming bills and the Personal Money Assistant. UC-015 includes UC-009 because marking a bill as paid requires the User to review and save the resulting Draft. UC-009 is repeated from Figure 2 to represent this required relationship.

The Personal Money Assistant uses the AI service to answer questions based on the User's own saved records without modifying financial records.


#### 1.7.4 Admin Use Case Diagram

```plantuml
@startuml
title DailyKhata - Admin Use Cases

left to right direction
skinparam packageStyle rectangle
skinparam shadowing false

actor "Admin" as Admin

rectangle "DailyKhata - Admin Dashboard" {
    usecase "UC-017\nLog in as Admin" as UC017
    usecase "UC-018\nView group statistics\nand platform health" as UC018
    usecase "UC-019\nBuild Custom Explorer report" as UC019
    usecase "UC-020\nExport report" as UC020
    usecase "UC-021\nManage shared lists" as UC021
    usecase "UC-022\nManage account status" as UC022
    usecase "UC-023\nView activity log" as UC023
}

Admin -- UC017
Admin -- UC018
Admin -- UC019
Admin -- UC020
Admin -- UC021
Admin -- UC022
Admin -- UC023

UC020 ..> UC019 : <<extend>>

note right of UC018
    Anonymous group statistics only.
    All analytics must satisfy
    the configured privacy rules.
end note

note right of UC020
    CSV and PDF exports follow
    the same privacy rules.
end note

@enduml
```

![Admin Use Case Diagram](diagrams/admin-use-cases.svg)

**Figure 4: Admin Use Case Diagram**

This diagram represents Admin authentication, group analytics, Custom Explorer, report exports, catalogue management, account status management and the Audit Log.

UC-020 extends UC-019 because exporting is an optional action when building a Custom Explorer report. All analytics and exports must pass through the privacy service. The Admin cannot access individual User financial records.


### 1.8 Use Case Relationship Summary

| Source use case | Relationship | Target use case | Purpose |
| :--- | :--- | :--- | :--- |
| UC-005 | `<<include>>` | UC-009 | Mandatory Draft review for manual entry |
| UC-006 | `<<include>>` | UC-009 | Mandatory Draft review for quick text entry |
| UC-007 | `<<include>>` | UC-009 | Mandatory Draft review for voice entry |
| UC-008 | `<<include>>` | UC-009 | Mandatory Draft review for receipt scanning |
| UC-015 | `<<include>>` | UC-009 | Mandatory Draft review before marking a bill as paid |
| UC-020 | `<<extend>>` | UC-019 | Optional report export |

All use case IDs, diagram groups and required relationships follow Section 6.1 of `guide/TEAM_PLAN.md`.

<!-- Section 2 (User Stories) is owned by Aleeza and will be added during integration. -->
