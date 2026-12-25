# DailyKhata: Documentation Standard

| Field | Details |
| :--- | :--- |
| **Version** | 1.0 (Final) |
| **Date** | 23 December 2026 |
| **Applies to** | Every DailyKhata document, diagram, table, code comment and commit message |

## 1. The Three Base Files

Read all three before writing anything.

| File | It decides |
| :--- | :--- |
| `APP_OVERVIEW.md` | What the product is and does |
| `DOCUMENTATION_INDEX.md` | Which documents to write, where to put them and in what order |
| `DOCUMENTATION_STANDARD.md` (this file) | How to write them |

For product facts, `APP_OVERVIEW.md` wins. For writing and format, this file wins. All three are kept in the root folder.

---

## 2. Rules for AI Tools and Writers

1. Read the three base files and any finished document that the new one depends on.
2. Write one document at a time, in the order given in the index.
3. Do not add, remove or change features, limits or numbers.
4. If information is missing or two statements conflict, ask the team. If the team cannot answer yet, write `TO BE DECIDED: <question>`. Never fill a gap with a guess.
5. A design choice may be proposed where the overview leaves it open (such as technology). Label it **Proposed** until the team approves it.
6. Record approved choices in `docs/DECISIONS_LOG.md`.
7. Do not describe anything as built, tested or measured unless there is proof in the repository.
8. Finish with the checks in Section 10 and report anything that failed.

---

## 3. Truth and Evidence

Keep these kinds of statements separate and make clear which is which:

| Kind | Meaning |
| :--- | :--- |
| Research finding | Something recorded from interviews, surveys or observation |
| Participant quote | Exact words from a saved record |
| Team analysis | The team's own reasoning |
| Requirement | Something the system must do |
| Proposed design | A technical choice not yet approved |
| Test result | Something measured, with date and method |

- Never invent interviews, people, quotes, surveys, numbers, statistics or sources.
- The example people in the overview are personas. Do not present them as real research participants.
- Use only research facts stated in the overview, or research records the team adds to the repository.
- Do not claim what a competitor lacks without a dated check.
- Cite outside facts with the source name, link and date checked.

---

## 4. Language

- Use simple English: common words and short sentences.
- Explain a technical word the first time it appears.
- Use British spelling (categorise, digitise, organisation, behaviour, colour, programme, licence as a noun).
- **Do not use the em dash (U+2014).** Use a comma, colon, full stop or brackets.
- Write plainly. No sales language or inflated claims.
- Vary sentence length. Avoid repeated patterns and filler.
- Give the fact once. Link to it from other places.

### 4.1 Fixed terms

| Use | Meaning or note |
| :--- | :--- |
| DailyKhata | Always one word |
| User | A personal account holder |
| Admin | Platform Administrator |
| Admin Dashboard | The Admin website |
| Personal Money Assistant | The in-app chat helper |
| Chart of Accounts | The hidden list of money groups |
| Product Ledger | The product history screen |
| Upcoming bill | A future bill that is not yet paid |
| Available to spend | Budget minus spending and unpaid bills |
| Draft | An entry that is not saved yet |
| PKR, Rs. | PKR for the currency, Rs. before amounts |
| Ration, Food | Two separate categories |

---

## 5. Priority Words

| Word | Meaning |
| :--- | :--- |
| Must Have | Required in Version 1. Every feature not marked Optional. |
| Should Have | Optional, listed under "Should Have" in the overview |
| Could Have | Optional, listed under "Could Have" in the overview |
| Future Scope | Possible later, not promised |
| Out of Scope | Never included |

The Admin's `CSV` and `PDF` export is Must Have. The User's export is Should Have.

---

## 6. Writing Requirements

### 6.1 Style

- One requirement states one thing.
- It must be clear and testable.
- Use **shall** for required behaviour: "The system shall ..."
- Do not use vague words such as "user-friendly", "fast", "where possible" or "maybe". Give a number or condition.

### 6.2 Codes

| Type | Format | Example |
| :--- | :--- | :--- |
| Business | `BR-###` | `BR-001` |
| Functional | `FR-[AREA]-###` | `FR-OCR-001` |
| Non-functional | `NFR-[QUALITY]-###` | `NFR-SEC-001` |
| Use case | `UC-###` | `UC-001` |
| User story | `US-###` | `US-001` |
| Test case | `TC-###` | `TC-001` |

Codes are never reused or renumbered. A removed item is marked "Removed".

| Area code | Covers |
| :--- | :--- |
| `AUTH` | Sign up, consent, login, account and deletion |
| `ENTRY` | Manual, text and voice entry, drafts |
| `OCR` | Receipt upload, reading and review |
| `CAT` | Categories and their suggestions |
| `COA` | Chart of Accounts and bookkeeping |
| `LEDGER` | History, search, editing and home screen |
| `PRICE` | Products, brands, Product Ledger and price comparison |
| `BUD` | Budgets and available to spend |
| `BILL` | Upcoming bills |
| `AI` | Personal Money Assistant |
| `ADMIN` | Admin accounts, catalogues, account status, audit log |
| `ANLY` | Analytics screens, Explorer and exports |
| `PRIV` | Privacy rules for Admin statistics |
| `LOC` | Urdu and language settings |
| `EXP` | User exports |

Quality codes: `SEC` (security and privacy), `PERF` (speed and load), `USAB` (ease of use), `COMP` (device support), `REL` (correct data and recovery).

### 6.3 Layout of one requirement

| Field | Content |
| :--- | :--- |
| Code and title | `FR-BILL-001: Add an upcoming bill` |
| Statement | The "shall" sentence |
| Priority | From Section 5 |
| Source | Section of `APP_OVERVIEW.md` |
| Acceptance criteria | How to check it, including error cases |

---

## 7. Markdown Files and Diagrams

- Write in Markdown first and keep it in Git.
- Name files as listed in the index.
- Start each document with a small table: version, date, status and authors.
- Status is **Draft**, **In Review** or **Approved**. Only the team can set Approved.
- Use one H1 title, then numbered H2 and H3 headings.
- Draw diagrams in Mermaid. If Mermaid cannot draw the diagram type correctly (such as a UML use case diagram), use PlantUML.
- Every diagram and table has a title and is explained in the text.
- Names in diagrams must match names in the text and database design.
- Use relative links between files.

---

## 8. Word and PDF Submissions

Convert only after the Markdown content is approved. If the university gives different rules, follow the university.

| Item | Rule |
| :--- | :--- |
| Page | A4 portrait. Landscape only for wide diagrams or tables. |
| Margins | Top, bottom and right 1 inch. Left 1.25 inches. |
| Font | Times New Roman |
| Body | 12 pt, justified, 1.15 line spacing, 6 pt after |
| Document title | 20 pt, bold, centred |
| Subtitle | 16 pt, bold, centred |
| Headings 1, 2, 3 | 16, 14 and 12 pt, bold, left, 12 pt before, 6 pt after |
| Heading 4 | 12 pt, bold italic |
| Heading numbers | Automatic Word numbering, never typed by hand |
| Table text | 10 or 11 pt, 3 pt after |
| Table design | Bold header, light grey fill (`#E7E7E7`), light grey borders (`#D9D9D9`), header repeats on new pages |
| Captions | Above tables, below figures, numbered automatically |
| Header | `DailyKhata \| Final Year Project`, 9 pt, right. Not on cover. |
| Footer | `Beaconhouse National University \| BS Computer Science` and `Page X of Y`, 9 pt, centred. Not on cover. |

Front pages, in order:

1. Cover: university, department, DailyKhata, document title, team names and student IDs, supervisor (Nouman Ali), academic year 2026-2027
2. Document control and revision history
3. Table of contents (Headings 1 to 3)
4. List of tables and list of figures, if any

Use a placeholder such as `[Student ID]` for details that are not known.

---

## 9. Changes

1. Product changes go into `APP_OVERVIEW.md` first.
2. Record the change, reason and date in `docs/DECISIONS_LOG.md`.
3. Update every affected document and the traceability matrix.
4. Raise the version number: small fix 1.0 to 1.1, major change 1.0 to 2.0.
5. Another team member reviews the change in Git before it is approved.

---

## 10. Checks Before a Document Is Finished

- [ ] Every feature matches `APP_OVERVIEW.md`, with nothing added or missing
- [ ] Every number and limit matches the overview
- [ ] No invented facts, and `TO BE DECIDED` items are listed for the team
- [ ] Nothing is described as built or tested without proof
- [ ] Simple British English and fixed terms
- [ ] Search finds no em dash (U+2014)
- [ ] Codes follow Section 6 and none are repeated
- [ ] Every requirement is testable and appears in the traceability matrix, once that exists
- [ ] Links work and diagrams display correctly

For Word or PDF submissions, also check:

- [ ] Format follows Section 8 and the official marking sheet
- [ ] Table of contents, captions and page numbers are updated
- [ ] No cut off text, lonely headings or badly split tables
