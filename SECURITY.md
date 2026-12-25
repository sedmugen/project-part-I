# Security Policy

DailyKhata is a student BS Computer Science Final Year Project at Beaconhouse National University (2026-2027), currently in the planning and documentation stage. No application, server, Admin Dashboard or supported release series exists yet.

Security and privacy rules described in [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) (and planned for `docs/SECURITY_AND_PRIVACY.md`) are **planned obligations**, not claims of implemented, tested or audited protection. Student maintainers handle reports as availability permits; there is no dedicated security team, guaranteed response time or bug bounty programme.

## Reporting a concern privately

Do not post vulnerability details, credentials, API keys, receipt images, personal financial data or private contact details in public issues or pull requests.

1. If GitHub displays **Report a vulnerability** in this repository's Security tab, use that private reporting route. This policy does not assume it is enabled.
2. Otherwise, team members should contact an uninvolved teammate or the project supervisor (Nouman Ali) privately through the established university or team channel. External reporters may use a private contact route voluntarily published on a maintainer's GitHub profile.
3. If no private route is available, open a minimal issue asking only for a private security contact, and wait for a private channel before sharing details.

Include the affected file, branch or commit, expected and observed behaviour, potential impact and minimal reproduction steps using synthetic data only. Share sanitised logs only when needed. Never copy exposed secrets, and test only with accounts and data you are authorised to use.

## Handling reports

A maintainer should acknowledge the report when available, assess its impact and coordinate a fix with another team member. The team should validate the fix, agree disclosure with the reporter and document the resolution without exposing private data. Reporters may follow up through the same private channel if they have not heard back.

For exposed secrets, revoke or rotate them promptly with the service provider. Removing a file in a later commit does not invalidate a secret or remove it from Git history. Coordinate any history remediation with the team before rewriting shared history.

## Planned security and privacy controls

The controls below are required in [`guide/APP_OVERVIEW.md`](guide/APP_OVERVIEW.md) before real user data is used. None are implemented yet.

- **Secrets and external services:** Keep secrets in local configuration or a secret store, never in source code, documents, examples or normal logs. Send only the minimum required data to external OCR, voice and AI services, and inform Users before first use.
- **Authentication and sessions:** Hash passwords (12 to 64 characters), require email verification, throttle logins after 5 failed attempts in 15 minutes without revealing whether an email exists, encrypt traffic with TLS, and enforce User session timeouts (30 minutes idle or 24 hours active). Enforce stricter Admin login controls: stronger password, two-step login, 15-minute idle timeout and query rate limits.
- **User data isolation, uploads and AI boundaries:** Prevent any User from accessing another User's records. Validate upload file types and sizes (`JPEG` or `PNG`, up to 10 MB) before OCR. Keep the **Personal Money Assistant** strictly read-only on the User's own saved records and protect against prompt injection hidden inside receipt text.
- **Admin privacy wall and k-anonymity:** Refuse Admin logins (`403 Forbidden`) on all personal user services. Serve Admin analytics only from separate anonymous tables using a database account that cannot read personal tables. Enforce k-anonymity (at least 10 different users and 20 purchases, never configurable below 5 users), complementary suppression, rounding to the nearest 5, minimum filter windows (7 days for area reports, 30 days for rare product or brand area reports), rough place and time buckets only (city/neighbourhood and 3-hour blocks), no free text or personal IDs, an uneditable Admin audit log, and deletion propagation within 24 hours (with backups expiring within 30 days).
- **Test data and scope limits:** Use synthetic data for development and Admin testing, labelled **Synthetic Demo Mode**. DailyKhata does not connect to banks or wallets, process payments, or claim formal compliance certifications (`PCI DSS`, `SOC 2`, `ISO 27001`).

## Policy updates

Update this policy with supported versions, active protections and a confirmed private reporting route once `docs/SECURITY_AND_PRIVACY.md` is complete and software releases begin.
