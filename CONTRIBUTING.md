# Contributing to DailyKhata

This repository supports a four-person BS Computer Science Final Year Project team at Beaconhouse National University (2026-2027). Keep changes focused, accurate and consistent with the three base documents in `guide/`:

- [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) (sole source of truth for product scope and rules)
- [`guide/DOCUMENTATION_INDEX.md`](guide/DOCUMENTATION_INDEX.md) (document catalogue, writing order and marking-sheet map)
- [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md) (writing, coding, diagram, submission and review rules)

## Plan and control scope

Create or use a GitHub issue for substantive work. State the goal, owner, relevant document or requirement codes, and a short acceptance checklist. Small spelling, formatting or link fixes can be described directly in a pull request.

Respect the priority levels defined in [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md): **Must Have**, **Should Have**, **Could Have**, **Future Scope** and **Out of Scope**. A Must Have feature must not depend on an Optional feature.

Do not invent features or guess missing product facts. If something is unclear or missing, ask the team, or write `TO BE DECIDED: <question>` until it is resolved. Label any unapproved technical choice (such as a framework or database) as **Proposed**.

To change product scope, rules or limits, follow Section 9 of [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md):

1. Update [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) first.
2. Record the change, reason and date in `docs/DECISIONS_LOG.md`.
3. Update every affected document and `docs/TRACEABILITY_MATRIX.md`.
4. Raise the version number (`1.0` to `1.1` for a small fix, `1.0` to `2.0` for a major change).
5. Obtain peer review in Git before marking a document **Approved**. Involve the supervisor (Nouman Ali) when academic or major scope decisions are required.

## Branches and commits

This team uses a **Two-Branch Workflow** (`main` + `develop` + short-lived task branches):

- **`main` (protected):** Submission and release baseline. Accepts changes only through a pull request from `develop` once a full deliverable or milestone is integrated and reviewed. Nobody commits or pushes directly to `main`.
- **`develop`:** Shared team integration branch. Every day-to-day task branch starts from `develop` and merges back into `develop` via pull request. Never delete `develop`.

Teammates still keep Git simple: only ever branch from and open pull requests into `develop`. There are no long-lived personal branches, no rebasing and no force pushing.

Start from an up-to-date `develop` and create one short-lived branch per task using lowercase words separated by hyphens:

- `docs/<short-description>` for documentation, for example `docs/12-srs-requirements`
- `feat/<short-description>` for implementation, for example `feat/receipt-review`
- `fix/<short-description>` for corrections
- `chore/<short-description>` for repository maintenance

Issue numbers are optional. Do not put personal information in branch names. Do not commit feature work directly to `main` or `develop`, force push shared branches or rewrite another contributor's history. If a branch falls behind, merge the latest `develop` into it and resolve conflicts with the affected author.

Make small, logically grouped commits with concise, imperative messages in plain British English and without em dash characters, for example `docs: add initial SRS draft` or `feat: implement receipt review screen`. Do not mix unrelated edits or generated binary submissions with behaviour changes.

Before committing, inspect `git status`, stage named files explicitly, and review `git diff --cached`. Never commit credentials, private data or another teammate's unrelated local changes.

### Copy-paste Git cheat sheet (5 steps for every task)

Run each command on its own line (this works in Windows PowerShell, Git Bash, macOS and Linux). Replace `docs/your-task-name` and `<file-path>` with your own values.

1. Update `develop`:

```text
git checkout develop
git pull origin develop
```

2. Create a task branch:

```text
git checkout -b docs/your-task-name
```

3. Check, stage and commit your changes:

```text
git status
git add <file-path>
git diff --cached
git commit -m "docs: short imperative summary"
```

4. Push your branch to GitHub:

```text
git push -u origin docs/your-task-name
```

5. Open a Pull Request on GitHub (`base: develop` <- `compare: docs/your-task-name`), fill in [`.github/pull_request_template.md`](.github/pull_request_template.md), and request review from a teammate. After approval, click **Merge pull request** (normal merge commit) and then **Delete branch**.

**Prefer a visual app?** VS Code Source Control and GitHub Desktop follow the exact same 5 steps: switch to `develop`, pull, create a new branch, commit your changes, publish the branch, and open a Pull Request targeting `develop` on GitHub.

### Safe recovery tips (common mistakes)

- **Edited files while still on `develop` or `main` (not committed yet):** Run the command below to move your uncommitted changes safely onto a new task branch:

```text
git checkout -b docs/your-task-name
```

- **Branch is behind `develop` or has a merge conflict:** Run these commands to bring the latest `develop` into your branch, fix the conflict markers with the affected teammate, then save and push:

```text
git checkout develop
git pull origin develop
git checkout docs/your-task-name
git merge develop
```

After resolving conflicts:

```text
git add <resolved-file>
git commit
git push
```

- **Clean up locally after your PR is merged:**

```text
git checkout develop
git pull origin develop
git branch -d docs/your-task-name
```

## Pull requests and review

1. Push your task branch and open a pull request targeting `develop` using [`.github/pull_request_template.md`](.github/pull_request_template.md). Use a draft pull request for early feedback.
2. Request review from at least one other team member. Rotate reviewers across the four-person team so everyone shares context. Authors must not approve their own pull request.
3. For high-risk areas, request a second teammate's review when available: authentication and User account isolation, double-entry bookkeeping and bill-total reconciliation, **Personal Money Assistant** read-only and grounding boundaries, and **Admin Dashboard** privacy and k-anonymity controls.
4. Resolve review comments and merge conflicts, and record manual checks explicitly while no automated checks exist. Ask reviewers to recheck substantive changes made after approval.
5. Merge with a normal merge commit after approval, then delete the completed task branch.

**Milestone merges from `develop` to `main`:** When a full deliverable or milestone on `develop` passes team cross-review, open a pull request targeting `main` (`base: main` <- `compare: develop`), get team approval, and merge with a normal merge commit. **Do not delete `develop`.**

Keep discussions constructive and follow [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

**GitHub branch protection settings (for the repository owner):** Configure these rules in GitHub under **Settings > Branches** or **Settings > Rules > Rulesets** (this document does not claim they are already active until configured):

- **`main` (required):** Require a pull request before merging (blocks direct pushes), require at least 1 approval (dismiss stale approvals when new commits are pushed), and block force pushes and deletion of `main`.
- **`develop` (recommended):** Require a pull request before merging (with at least 1 approval), and block force pushes and deletion of `develop`.

## Documentation workflow and standards

Write project documents in Markdown inside `docs/`, one document at a time, in the order listed in [`guide/DOCUMENTATION_INDEX.md`](guide/DOCUMENTATION_INDEX.md) (starting with `docs/AI_CONTEXT.md` if used, `docs/DECISIONS_LOG.md`, `docs/SRS.md` and `docs/TRACEABILITY_MATRIX.md`).

Follow [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md) for every document:

- **Requirement and artefact codes:** Use `BR-###`, `FR-[AREA]-###` (`AUTH`, `ENTRY`, `OCR`, `CAT`, `COA`, `LEDGER`, `PRICE`, `BUD`, `BILL`, `AI`, `ADMIN`, `ANLY`, `PRIV`, `LOC`, `EXP`), `NFR-[QUALITY]-###` (`SEC`, `PERF`, `USAB`, `COMP`, `REL`), `UC-###`, `US-###` and `TC-###`. Never reuse or renumber codes; mark removed items as `Removed`. For repository-only changes, state not applicable rather than inventing a code.
- **Language and formatting:** Use simple British English, keep sentences clear and plain, use the fixed canonical terms (`DailyKhata`, `User`, `Admin`, `Admin Dashboard`, `Personal Money Assistant`, `Chart of Accounts`, `Product Ledger`, `Upcoming bill`, `Available to spend`, `Draft`, `PKR`, `Rs.`, `Ration`, `Food`), and never use em dash characters (`U+2014`).
- **Truth and evidence:** Separate research findings, participant quotes, team analysis, requirements, proposed designs and test results. Never invent interviews, quotes, survey percentages, competitor claims or measured results. Example personas are not real participants.
- **Diagrams:** Use Mermaid by default, or PlantUML when Mermaid cannot represent a diagram type accurately (such as a UML use case diagram). Give every diagram and table a title and explanation, and match names across text and diagrams.
- **Word and PDF submissions:** Convert only after Markdown content is approved, following Section 8 of [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md) and any superseding university rules. Agree one editor per binary `.docx` file at a time because Word files cannot be merged reliably.
- **AI-assisted drafting:** Supply the three base files in `guide/` and follow Section 2 of [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md). Verify every fact, number, code and link before opening a pull request, and disclose AI assistance where required by university policy.

## Validation and testing

At the current documentation stage, no application code or automated test suite exists. Before requesting review on a document, complete the checks in Section 10 of [`guide/DOCUMENTATION_STANDARD.md`](guide/DOCUMENTATION_STANDARD.md):

- Every feature, number and limit matches [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md), with nothing added or omitted.
- No invented facts remain, and open questions use `TO BE DECIDED: <question>`.
- Nothing is described as built, tested or measured without evidence in the repository.
- Writing uses simple British English, fixed terms and zero em dash characters (`U+2014`).
- Codes follow the standard with no duplicates, links resolve and diagrams display properly.

Once technology choices are recorded in `docs/DECISIONS_LOG.md` and implementation begins:

- Document repeatable setup, build, lint and test commands in `docs/SETUP_AND_CODING_GUIDE.md` and [`README.md`](README.md).
- Link test cases (`TC-###`) to SRS requirements in `docs/TESTING_PLAN.md` and `docs/TRACEABILITY_MATRIX.md`.
- Verify key workflows: draft-first review and manual fallback, double-entry balance and exact totals after edits or deletion, User account isolation, budget and **Available to spend** calculations, **Product Ledger** unit comparisons, **Personal Money Assistant** read-only grounding, and **Admin Dashboard** privacy rules (isolated database account, `403 Forbidden` on personal endpoints, k-anonymity of at least 10 users and 20 purchases with a floor of 5, complementary suppression, rounding, immutable audit log and 24-hour deletion propagation).
- Use synthetic or anonymised fixtures only, and clearly label synthetic Admin demos as **Synthetic Demo Mode**.
- Report the device, dataset and conditions for OCR (20-receipt test set), AI (3 repeated calculation runs), load (10 accounts with 1,000 expenses each) and usability (5-user trial) checks. Disclose mocked services and never present targets as measured results.

## Security, privacy and licensing

Report security or privacy concerns privately through [`SECURITY.md`](SECURITY.md), never in public issue details. Store local secrets in `.env` (ignored by `.gitignore`) and commit only sanitised `.env.example` templates. Ignore rules help reduce mistakes but do not replace inspecting `git diff --cached`.

Contribute only material you have permission to share. Original contributions are made under the repository's [MIT License](LICENSE). Preserve third-party notices, cite external sources with link and date checked, and respect institutional assets such as the university logos in `assets/bnu-logo/`.
