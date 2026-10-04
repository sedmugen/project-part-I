# Competitive Analysis: DailyKhata and Existing Applications

## 1. Overview and Sources

This document compares DailyKhata with five competing mobile applications based on their public app listings and documented features.

### Scope and Evaluation Rules
- **DailyKhata Column:** Reflects the proposed system design and requirements baseline.
- **Competitor Columns:** Evaluated strictly from public app store descriptions, official landing pages, and published feature overviews.
- **Marking Rules:**
  - **Yes:** The feature is explicitly documented in the public listing.
  - **No:** The feature is not documented in the public listing.
- **Row Selection:** Restricted exclusively to capabilities where DailyKhata is **Yes** and **Must Have**.

### Sources and Verification Date
- **Verification Date:** 4 October 2026.
- **Smart Expense Manager:** Google Play Store listing (designed for Pakistan; offline receipt scanner; English and Urdu support).
- **Cortix SL:** Official product website and Google Play listing (PKR expense tracker; AI OCR; voice commands; budgets; exports).
- **Raqam:** Official product website (`getraqam.app`) and app listing (natural-language chat entry; line-item receipt extraction; budgets; multi-currency).
- **Price Diary Expense Tracker:** Google Play Store listing (AI receipt scanning; grocery store price comparisons; item price trends; voice entry).
- **Spendee:** Official website (`spendee.com`) and app store listings (AI receipt scanner; category budgets; multi-currency; bank links).

---

## 2. Feature Comparison Matrix

*Note: In competitor columns, "No" signifies that the capability is not documented in the public listing.*

| Feature (DailyKhata Must Have) | DailyKhata (Proposed) | Smart Expense Manager | Cortix SL | Raqam | Price Diary | Spendee |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Pakistani Rupee (PKR) primary focus | **Yes** | Yes | Yes | Yes | No* | Yes |
| Voice cash expense entry | **Yes** | No* | Yes | No* | Yes | No* |
| Receipt image capture and OCR | **Yes** | Yes | Yes | Yes | Yes | Yes |
| Purchase line items extracted from receipt | **Yes** | No* | No* | Yes | Yes | No* |
| Text entry without receipt | **Yes** | Yes | Yes | Yes | Yes | Yes |
| Mandatory user review and confirmation screen before saving | **Yes** | Yes | Yes | Yes | Yes | Yes |
| Culturally familiar local category labels (e.g. Ration) | **Yes** | Yes | No* | No* | No* | No* |
| Item-level product price history over time | **Yes** | No* | No* | No* | Yes | No* |
| Equivalent-unit price comparison across brands and sizes | **Yes** | No* | No* | No* | No* | No* |
| Conversational AI assistant grounded in own records | **Yes** | No* | No* | Yes | No* | No* |
| Monthly overall and per-category budgets | **Yes** | No* | Yes | Yes | No* | Yes |
| Upcoming payments tracking with past-due flags | **Yes** | No* | No* | No* | No* | Yes |
| Proper double-entry records behind simple categories | **Yes** | No* | No* | No* | No* | No* |

*\* Marked "No" because the feature is not documented in the public listing.*

---

## 3. Product Positioning

DailyKhata is designed as a personal and household expense ledger for Pakistani users handling cash and paper receipts. 

Most expense trackers treat a saved receipt as a single static total with a generic category tag. 

DailyKhata decomposes a confirmed receipt into individual purchase-line records linked to a structured Chart of Accounts and product intelligence ledger. 

After an expense is saved, DailyKhata updates balanced double-entry accounting records, computes net unit price history, and updates category budget consumption. 

These structured records then allow the read-only AI Financial Assistant to answer factual spending questions, track price changes across pack sizes, and explain monthly budget balances.

---

## 4. Rows Where DailyKhata Does Not Clearly Win

DailyKhata shares parity with or faces strong competition from existing applications in several core areas:

1. **Receipt Image Capture and OCR:**
   - All five examined competitors document receipt scanning or AI receipt OCR. DailyKhata shares this baseline capability rather than offering an exclusive entry path.
2. **Text Entry Without Receipt:**
   - All five competitors provide manual or quick text entry for no-receipt transactions.
3. **Mandatory Review Before Saving:**
   - Competitors allow users to inspect and correct OCR-scanned amounts prior to final transaction confirmation.
4. **Voice Cash Expense Entry:**
   - Cortix SL and Price Diary already document voice-based transaction entry and spoken logging.
5. **Monthly Budgets:**
   - Cortix SL, Raqam, and Spendee document category and monthly budgeting with progress tracking and threshold notifications.
6. **AI Assistance and Conversational Ingestion:**
   - Raqam provides natural-language chat interactions and expense explanations.
7. **Multi-Currency and Automated Bank Links:**
   - Spendee and Raqam support multiple international currencies and bank or e-wallet integrations. DailyKhata deliberately excludes these capabilities to focus strictly on Pakistani cash, receipts, and manual personal workflows.
