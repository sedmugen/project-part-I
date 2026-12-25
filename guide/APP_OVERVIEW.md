# DailyKhata: Application Overview

| Field | Details |
| :--- | :--- |
| **Version** | 1.0 (Final) |
| **Date** | 23 December 2026 |
| **Project** | BS Computer Science Final Year Project (2026-2027), Beaconhouse National University |
| **Team** | Saad Mughal, Khadijah Zahoor, Zainab Ali Baig, Aleeza Qaiser |
| **Supervisor** | Nouman Ali |
| **Approval** | The team and the supervisor agreed to the scope, including the Admin role. Section 21 lists detailed choices that the team should still check. |

---

## 0. How to Use This Document

This is the only source of truth for DailyKhata. Write all later documents from it, such as the SRS, design document, database design, test plan and user manual.

Rules for anyone (person or AI) writing from this file:

1. Use only this file for what the product is and does.
2. Do not add features that are not written here.
3. If something is not written here, ask the team. Do not guess.
4. Features marked **Optional** are not required. Everything else is required in Version 1.
5. Numbers for speed and accuracy are **targets**, not measured results.
6. Nothing has been built yet. Do not describe any part as working or tested.
7. Follow `DOCUMENTATION_STANDARD.md` for writing style and requirement codes.

---

## 1. What Is DailyKhata?

DailyKhata is a mobile app that helps people in Pakistan keep track of personal and household spending. It is made for people who often pay with cash and get paper receipts.

- The name is written as one word: **DailyKhata**.
- Money is in Pakistani rupees (**PKR**).
- Time is Pakistan time (`Asia/Karachi`).
- Users have an Android app.
- The team's administrators have a separate website called the **Admin Dashboard**.

DailyKhata helps a user to:

- add expenses quickly
- see where the money goes
- see how prices change
- stay inside a monthly budget
- ask simple questions about their own spending

DailyKhata is **not** a bank app, a payment app or a shop management system.

---

## 2. Problems It Solves

| Problem | How DailyKhata helps |
| :--- | :--- |
| Paper receipts get lost or fade. | The user takes a photo and the details are saved. |
| Small cash spending is forgotten. | The user adds it by form, text or voice. |
| Typing everything takes too long. | The app reads receipts and short sentences. |
| One receipt has many kinds of items. | Each item gets its own category. |
| People do not trust automatic sorting. | The user checks and fixes everything before saving. |
| Price increases are hard to notice. | The app keeps the price history of each product. |
| People spend money that is needed for bills. | Unpaid bills are subtracted from the money left. |
| Nobody can see general shopping trends safely. | Admins see only group totals, never one person's records. |

The first five problems came up in the team's research (22 interviews and surveys, plus informal observation). Raw transcripts and consent forms are not available, so do not add quotes or percentages from this research.

---

## 3. Who Uses DailyKhata

There are two login roles.

### 3.1 User

One account belongs to one person. There are no shared or family logins. The main age group is 18 to 50, but any adult can use the app.

| Example person | Type | Main need |
| :--- | :--- | :--- |
| Ayesha Tariq, 34 | Homemaker | Track groceries and prices, check weekly household spending |
| Bilal Ahmed, 27 | Salaried worker | Track bills and monthly costs, ask quick questions |
| Hamza Sheikh, 21 | University student | Add small cash purchases fast, watch allowance spending |
| Usman Raza, 41 | Small shopkeeper | Track shop petty cash and supplier receipts only |

Shopkeepers do not get customer sales, credit books (`udhaar`), stock or cash register features.

Some people only **see shared summaries** and have no login, for example a spouse (Zubair Hassan) or an outside accountant.

### 3.2 Platform Administrator (Admin)

The Admin looks after the platform and studies group trends. This is a separate account with a separate login. There is one Admin role in Version 1. The team creates Admin accounts directly. Nobody can sign up as an Admin.

**An Admin can:**

- see anonymous group statistics
- manage shared lists (categories, account templates, brands, product types, stores, areas)
- see basic account details: account status, join month and city counts
- find an account by email to suspend it, reactivate it or send a password reset link (this shows no spending data)
- watch system health, errors, costs and data quality
- read the Admin activity log
- raise privacy limits, but never lower them below the safety minimum

**An Admin can never:**

- see one person's expenses, receipts, photos, notes, budgets, bills or chats
- search for a person to see what they bought
- log in as a user
- run direct database queries on personal data
- turn privacy protection off

---

## 4. Sign Up, Consent and Account

### 4.1 Sign up and login

1. The user enters a display name, email and password.
2. The app shows the privacy policy and a clear, separate notice about group statistics (see 4.2).
3. The user must tap **I agree**. Without this, no account is created.
4. The app sends a message to verify the email.
5. The user logs in. The user can log out at any time.

Sign in is by email and password. Phone number login is not included.

### 4.2 Group statistics consent

- Anonymous group statistics are **always on** for every account.
- There is no switch to turn it off.
- The notice says in simple words: what data is used, why, what is never shown to Admins, and that deleting the account removes the data.
- Installing the app from the Play Store is not treated as consent. The user agrees inside the app.
- The app saves the date and policy version that the user agreed to.
- If the policy changes in an important way, the user is asked to agree again.

### 4.3 Account features

- Change display name.
- Choose the default month shown in summaries.
- Change password.
- Reset a forgotten password by email.
- Set a home city and area (**optional**, never a street address).
- **Delete the whole account** from inside the app, and request deletion from a web page.

---

## 5. Adding an Expense

There are five ways to add an expense. All of them create a **draft** first. Nothing is saved until the user checks it and taps **Save**.

| Way | How it works |
| :--- | :--- |
| Manual form | Enter amount, short description and date. |
| Quick text | Type a note such as "Rickshaw 350 rupees". |
| Voice | Speak the note. The app shows the words as text that can be edited. |
| Receipt scan | Take a photo or upload a picture (`JPEG` or `PNG`, up to 10 MB). |
| Paid upcoming bill | Tap "Mark as paid" on a bill (see Section 11). |

### 5.1 Rules for every expense

- The amount must be more than zero, with up to 2 decimal places.
- The date can be today or in the past, not in the future.
- The purchase date decides which month the expense belongs to. The day it was typed does not.
- Words like "yesterday" use Pakistan time.
- The user chooses how it was paid: **Cash** (default) or **Bank/Card**. This is only a label. The app does not connect to any bank.
- Each expense has one payment method.
- The app does not show cash or bank balances.
- There is no income or refund entry.

### 5.2 Receipt scanning steps

1. The user takes or uploads a picture.
2. The app checks the file type and size.
3. A loading message is shown.
4. Text reading (**OCR**, which means reading printed text from a picture) gets the text.
5. The original text is kept and never changed.
6. The app finds: store name, store area, date, time, items, quantities, units, unit prices, item discounts, line totals and bill total.
7. Unsure values are marked.
8. The app suggests a category for the bill and for each item.
9. On the **review screen** the user can fix anything, add or remove items, finish by hand or throw the draft away.
10. The user taps **Save**.

If scanning fails or takes more than 60 seconds, the user can retry or type the expense by hand.

Scanning is for clear printed receipts in English or Latin letters, usually with 3 to 12 items. Reading printed Urdu receipts is not promised.

### 5.3 Totals, discounts and tax

- Items plus tax, service charge, rounding and adjustments must equal the final bill exactly.
- An item discount is saved on that item.
- A discount on the whole bill is shared across items by their price. Any leftover paisa goes to the largest item.
- Tax and service charges are separate lines. They count in spending but not in product price history.
- Partly paid bills are not supported.
- If a new expense has the same store, date and total as an old one, the app warns about a possible duplicate. The user can still save it.

---

## 6. Categories and Hidden Bookkeeping

- The default categories are **Ration**, **Food**, **Transport**, **Utilities**, **Healthcare**, **Household Supplies**, **Education**, **Clothing**, **Entertainment** and **Other**. The Admin can manage this list.
- The app suggests a category. The user confirms or changes it.
- Behind the scenes there is a **Chart of Accounts**, which is a list of money groups: what you own (such as cash), what you owe, and spending types.
- Every saved expense uses **double-entry bookkeeping**: it records where the money went and where it came from. Both sides must be equal.
- Products link to a category account. There is no separate account for each product.
- The structure supports money owed (liabilities), but Version 1 screens offer only Cash and Bank/Card.
- Users never see account codes, debits, credits or journals.

---

## 7. Products and Price History

### 7.1 Seven things kept separate

| # | Item | Example |
| :--- | :--- | :--- |
| 1 | Original receipt text | SURF XL 1KG |
| 2 | Clean item name | Surf Excel 1kg |
| 3 | Exact product (brand and pack size) | Surf Excel 1kg |
| 4 | Brand | Surf Excel |
| 5 | General product type | Laundry Detergent |
| 6 | Category | Household Supplies |
| 7 | Hidden account | Set by the system |

### 7.2 The 15 details saved for each receipt item

1. `product_name`
2. `brand`
3. `canonical_product_type` (general product type)
4. `merchant` (store)
5. `date`
6. `quantity`
7. `unit`
8. `unit_price`
9. `discount`
10. `net_rate` (price per unit after discount)
11. `line_total`
12. `category`
13. `category_level_account`
14. `receipt_id`
15. `original_text`

### 7.3 Price rules

- The **Product Ledger** screen shows all past purchases of a product over time.
- Price history uses the price **after** discount.
- Different sizes are compared by price per unit, for example per kg.
- A comparison is made only when units are known and can be converted.
- If a size is missing, the app says so.
- An unknown quantity is never guessed as 1.
- Different brands and pack sizes are never merged.

---

## 8. History, Search, Editing and Home Screen

- Expenses are listed from newest to oldest purchase date. Items with the same date stay in a fixed order.
- Search and filter by date range, category (including items inside a receipt), store or item words, and price (lowest and highest amount).
- The user can edit or delete a saved expense. Delete asks for confirmation.
- If the same expense was changed somewhere else in the meantime, the app warns before saving.
- Every edit or delete updates totals, bookkeeping, budgets, product ledger and price history.
- The home screen shows this month's total, category totals, number of expenses, budget status and upcoming bills.
- A receipt is never counted twice: category totals use the items, not the items plus the bill total.

---

## 9. Monthly Budgets

- The user can set, change and delete an **overall** monthly budget.
- The user can also set a budget for **each category**.
- The app shows the amount spent, amount left and percentage used.
- An in-app warning appears at **80%**. A "budget exceeded" alert appears at **100%**.
- A budget never blocks the user from saving an expense.

---

## 10. Available to Spend

**Available to spend = Budget - Spent this month - Unpaid bills**

- "Unpaid bills" means bills due in the current month plus older overdue bills.
- The overall budget subtracts all of these bills.
- A category budget subtracts only the bills in that category.
- If the result is below zero, the app shows "Over by Rs. X".

---

## 11. Upcoming Bills

- The user records a future one-time bill: name, expected amount, due date and category.
- An unpaid bill is **not** an expense. It is not in history, totals or bookkeeping.
- It does lower "available to spend".
- After the due date, it is marked **overdue**.
- The app never marks a bill as paid by itself.
- When the user taps **Mark as paid**, the app makes a draft. The user checks the real amount, date and payment method, then saves it.
- The expense is counted on the date it was paid.
- The user can edit or delete an unpaid bill.
- Repeating bills are not included.

---

## 12. Personal Money Assistant

This is a chat helper inside the app. It uses **AI** (software that understands everyday language).

**It can:**

- answer questions about the user's own past expenses and monthly totals
- compare categories and time periods
- find repeated or unusually high spending
- report budget status and unpaid bills
- compare prices of products, brands and pack sizes
- suggest ways to save, based on the user's own records
- understand follow-up questions

**It must:**

- use only the user's own saved records
- show which parts are **facts**, **calculations** and **suggestions**
- say when data is missing
- never invent numbers
- never divide by zero to report a percentage increase

**It cannot:**

- add, change or delete records
- move money
- give stock, investment, tax or banking advice
- answer unrelated questions

Chat history stays with the account until the user deletes it or deletes the account.

---

## 13. Admin Dashboard

The Admin Dashboard is a desktop website. It shows **group** information only. All parts below are in Version 1.

### 13.1 Screens

Overview, Geography, Products and Brands, Stores, Timing, Spending and Prices, Behaviour and Baskets, Platform Quality, Custom Explorer, Catalogues, Account Status and Audit Log.

### 13.2 The seven analytics areas

**A. Places (city and neighbourhood)**
- Top products, stores and categories in each place
- Average and middle (median) spending per visit and per month
- Comparison between places, such as DHA and Bahria Town
- Changes over time
- Price of the same staple item in different places

**B. Products and brands**
- Most and least bought products
- Top brands and each brand's share within a product type
- Popularity in different places
- Rising and falling products
- Average quantity and pack size
- How often people buy the same product again
- Discount frequency and price trends

**C. Stores**
- Most and least visited stores
- Growth or fall in visits
- Average spending per visit
- Top products and categories at each store
- Reach across areas
- Busy hours and days at each store
- Average discount seen at each store

**D. Time**
- Busy and quiet hours and days
- Weekly, monthly, pay-day and seasonal patterns (such as Ramadan, Eid and school start)
- Highest and lowest spending periods
- Delay between buying and recording (same hour, same day, next day, 2 to 3 days, 4 or more days)
- Changes in shopping times

**E. Spending and prices**
- Total and average spending
- Share of each category
- Most and least costly categories
- Average monthly Ration spending per active user
- Comparisons between places
- Month-by-month and year-by-year changes
- Price rises for products with comparable units

**F. Shopping habits**
- Products often bought together on one receipt
- Typical number of items and spending per visit
- Usual days between repeat purchases
- How often people shop, shown as group shares
- Differences between areas
- How category shares move together over months
- Which entry method people use most
- Changes in preferences over time

**G. Platform health**
- Total expenses and receipt items recorded
- Active users per day, week and month, and growth
- Most active cities and areas
- Most used categories
- How complete the data is (items, store, area, time, brand, unit)
- How often users correct scanned receipts
- Uptime, errors, response time and API costs for scanning, voice and AI

### 13.3 Custom Explorer

The Admin builds reports from a fixed, safe list of choices. The Admin cannot type free database queries.

| Choice | Options |
| :--- | :--- |
| Measure | Purchase count, number of shoppers (rounded), total spend, average spend, median spend, average price per unit, average quantity, discount rate, percentage change, bought-together count and share |
| Group by | Month, week, weekday, hour block, delay group, city, area, store, store type, category, product type, product, brand, entry method |
| Filter | Dates, city or area, store, product or product type, brand, category, shopping frequency, entry method |
| Compare | Area with area, period with period, store with store, brand with brand |

The Admin can save filter sets and export results as `CSV` or `PDF`. Exports follow the same privacy rules.

Example: "Top 5 grocery products in Bahria Town in the last 3 months" means measure = purchase count, group by = product, filters = category Ration, area Bahria Town, last 90 days.

### 13.4 How charts are shown

Charts include ranked bars, trend lines, heat maps (such as weekday by hour), comparison tables, pair tables and progress bars.

Every chart or table shows:

1. a short plain summary of the main point
2. the filters and time period
3. how much of the data it is based on, for example "64% of receipts had an area"
4. a clear note when something is hidden for privacy (never shown as 0)

---

## 14. Privacy Rules for Admin Statistics

These rules are required before real user data is used.

1. **No personal access.** Admin logins are refused (`403 Forbidden`) by all personal user services.
2. **Separate data.** Admin statistics are read only from separate anonymous tables, using a database account that cannot read personal tables.
3. **Minimum group size.** A number is shown only if it comes from at least **10 different users and 20 purchases**. This is called **k-anonymity**. The Admin can raise these limits. The user limit can never go below 5.
4. **No working it out by subtraction.** If one small row is hidden and a total would reveal it, a second row is also hidden.
5. **Rounded counts.** Small user and purchase counts are rounded to the nearest 5.
6. **Limits on narrow filters.** Area reports cover at least 7 days. Rare product or brand reports by area cover at least 30 days. Very narrow filter combinations are blocked.
7. **Rough place and time only.** Only city and neighbourhood, and 3-hour blocks. No GPS, street address or exact time.
8. **No free text.** Receipt text, notes, descriptions and photos never enter admin tables. Only names from the clean shared lists are shown.
9. **No identity.** Names, emails and user IDs are removed. A changing, one-way code is used only to count different users.
10. **Deletion.** Deleted expenses and accounts leave the statistics within 24 hours.
11. **One checkpoint.** Every chart, report and export passes through one privacy service.
12. **Activity log.** Every Admin login, search, filter, export, list change and account action is recorded. The log cannot be edited.
13. **Safer Admin login.** Stronger password, two-step login, logout after 15 minutes of no use, and a limit on how many queries can be run.

---

## 15. Data the System Keeps

| Data group | Main fields |
| :--- | :--- |
| User account | ID, email, scrambled password, display name, default month, role (`user` or `admin`), status (`active` or `suspended`), email verified, agreed policy version and date, optional home city and area |
| Expense | ID, owner, purchase date, saved date, store name, total, category, payment method, original receipt text, edit version |
| Expense analytics details | city, area and how they were found, optional purchase time and source, clean store link, entry method, edited-after-scan flag, item count, completeness flags |
| Receipt item | The 15 details in 7.2 |
| Catalogues | Categories, Chart of Accounts, brands, product types, products, stores (name, type, area, other spellings), areas (city, neighbourhood, zone, other spellings) |
| Bookkeeping | Journal entries with equal debits and credits |
| Budget | Owner, month, category or overall, amount |
| Upcoming bill | Owner, name, expected amount, due date, category, status |
| Chat | Owner, messages, date |
| Receipt photo (**Optional** feature) | Image file linked to an expense |
| Admin | Activity log, saved report filters, privacy settings |
| Anonymous statistics | Basket, item and summary tables with no personal details |

Entry methods are: `camera_ocr`, `upload_ocr`, `manual`, `text`, `voice`, `upcoming_payment`.

**Keeping entry fast:** users are never forced to enter brand, store, area, pack size or time. These come from the receipt when printed, or from the optional home area. Otherwise they stay empty and are shown as "Not recorded". The home area is used only to suggest a location, and its source is saved. It does not prove where the purchase happened.

---

## 16. Quality Targets

### Speed and size
- Normal taps respond within 1 second.
- Search and home screen load within 3 seconds in at least 19 of 20 tries.
- Scanning and the assistant show a loading sign within 1 second and stop with a retry option at 60 seconds.
- Test load: 10 accounts with 1,000 expenses each, used together.
- Admin charts use summaries that are prepared in advance (refreshed at least once a day).

### Security
- Passwords are hashed (scrambled so they cannot be read).
- Passwords are 12 to 64 characters.
- Users are logged out after 30 minutes of no use or 24 hours of active use.
- After 5 wrong tries in 15 minutes, login slows down. Messages do not reveal whether an email exists.
- Internet traffic is encrypted (TLS).
- Passwords, secret keys and private amounts are not put in app code or normal logs.
- Fake or oversized image files are rejected before scanning.
- No user can reach another user's data, even if receipt text tries to trick the AI.
- Outside OCR, voice and AI services get only the data they need, and the user is told before first use.

### Reliability and deletion
- Bad internet or a failed outside service must not destroy saved records or create duplicates on retry.
- A deleted item is hidden at once. Live data and photos are erased within 24 hours. Backups expire within 30 days.

### Accuracy
- On 20 clear English printed receipts, before user edits: at least 85% of final totals and 70% of item lines are correct.
- Fixed AI test questions give 100% correct calculations, repeated 3 times.

### Ease of use
- At least 4 of 5 test users finish manual entry, receipt fixing and search without help.
- Works on Android 11 or newer, 4 GB RAM, 360px wide screens, with 150% text size and no sideways scrolling.
- If Urdu is built, a fluent reader checks every screen, reply and right-to-left layout.

### Flexibility
- OCR, voice, AI and storage services can be swapped without rebuilding the app.

---

## 17. Optional Features (Only If Time Allows)

**Should Have**
- Urdu language (with right-to-left layout and Urdu assistant questions)
- Export the user's own expenses as `CSV` or `PDF` (at least one, both if possible, with protection against harmful spreadsheet formulas)
- Rename standard categories without breaking bookkeeping
- Spending charts that match the totals
- Two-month comparison screen
- Saved receipt photo archive
- Copy last month's budget

**Could Have**
- User-made categories linked to hidden accounts
- Offline drafts for manual, text or voice entries
- Daily reminder to add expenses
- Household summary export to share with family

---

## 18. Not in This Project

**Possible later, not promised:** bank, card and wallet syncing; shared family accounts; store e-receipts; repeating bills and scheduled payments; spending predictions; machine-learning alerts; more languages and currencies; shop business tools; splitting the Admin role into more levels.

**Never included:**
- bank links, card syncing, Easypaisa or JazzCash connections, open banking
- reading bank SMS messages
- sending or receiving money, or paying bills
- shop sales, `udhaar`, inventory, payroll, cash register or company systems
- tax filing, legal accounting audits or bank-level certifications (`PCI DSS`, `SOC 2`, `ISO 27001`)
- investment tracking, credit scoring or bank fraud detection
- investment, tax or banking advice
- support for millions of users
- scanning or AI without internet
- any Admin view of one person's private data

---

## 19. Technology

| Part | Decision |
| :--- | :--- |
| User app | Android first. iPhone and user website are not in Version 1. |
| Admin | Separate desktop website with its own `/admin/*` services |
| Mobile framework | Not chosen yet: Flutter or React Native |
| Server | Not chosen yet: Python FastAPI or Node.js |
| Database | Not chosen yet: PostgreSQL or SQLite. The team must confirm the choice can enforce the separate Admin database access in Section 14. |
| OCR | Not chosen yet: Google Cloud Vision or Tesseract |
| Voice to text | Not chosen yet: Android speech tool or cloud service |
| AI model | Not chosen yet: Google Gemini is a candidate |
| Hosting and file storage | Not chosen yet |

The team does not build or train its own OCR or AI models. No big data tools (Spark, Hadoop, Kafka) are needed.

---

## 20. Build Order, Limits and Risks

Everything except the Optional features belongs to Version 1. Build it in this order:

| Step | What is built |
| :--- | :--- |
| 1 | Accounts, roles, consent, data structure, catalogues, bookkeeping |
| 2 | Five entry methods, review screen, history, search, product ledger |
| 3 | Budgets, upcoming bills, Money Assistant |
| 4 | Admin login, activity log, privacy service, main dashboard, catalogue and account screens |
| 5 | Custom Explorer, comparisons, exports |
| 6 | Advanced insights: bought together, repeat cycles, seasons, price rises by area |

**Assumptions and limits**
- Four undergraduate students, two semesters, small budget.
- Scanning and AI need internet.
- Users are willing to check scanned details.
- The app only knows what the user records.
- Admin statistics describe app users only, not all of Pakistan.
- Competitor comparisons used public app store listings checked on 4 October 2026: Smart Expense Manager, Cortix SL, Raqam, Price Diary and Spendee.

**Main risk:** Version 1 is large. If time runs short, the team must formally agree what to move, starting from Step 6 and working backwards.

**Testing Admin features:** use made-up data for many fake users across areas such as DHA, Bahria Town and Johar Town. Screens using it are labelled "Synthetic Demo Mode". Real privacy limits stay on for real data.

---

## 21. Choices for the Team to Check

These detailed choices are written above as final rules. Change any that the team does not want.

1. Email and password login, with email verification and password reset.
2. Account deletion in the app and on the web.
3. A separate **I agree** screen for group statistics at sign up.
4. Payment method is Cash or Bank/Card only, with no balances shown.
5. No future-dated expenses.
6. Sharing of whole-bill discounts, separate tax lines, no part payments, duplicate warning.
7. Bills counted in "available to spend": this month and overdue.
8. 80% and 100% budget alerts.
9. Chat history kept until the user deletes it.
10. Privacy limits: 10 users, 20 purchases, floor of 5, rounding, 7 and 30 day windows, 3-hour blocks.
11. Admin: one role, two-step login, 15-minute timeout, lookup by email for account actions only.
12. Automatic reading of store area and time from receipts.
13. Build order in Section 20.
14. The default category list in Section 6.

---

## 22. Word List

| Word | Meaning |
| :--- | :--- |
| Draft | An expense that is not saved yet |
| OCR | Reading printed text from a picture |
| Net rate | Price per unit after discount |
| Canonical | The one clean, standard name for something |
| Chart of Accounts | The hidden list of money groups |
| Double entry | Recording both where money went and where it came from |
| k-anonymity | Hiding small groups so no person can be identified |
| Aggregate | A total or average made from many records |
| MVP | The first complete version |
