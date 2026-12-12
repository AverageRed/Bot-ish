---
name: ship-gate-qa-and-security
description: >-
  Vera's pre-launch QA firewall, security hygiene, billing safety, and App
  Store/Play Store compliance skill inspired by obra/superpowers
  verification-before-completion. Use before any public beta, store submission,
  or production release across the founder's projects.
---

# Ship-Gate QA, Security & Store Compliance Audit

Grounded in `obra/superpowers` (`verification-before-completion`) + OWASP + Apple App Store / Google Play + Polar/Paddle billing safety.

## Golden Rule: Evidence Before Claims
Never mark a check PASS without reading the exact file, route, or command output that proves it. Always cite `path/to/file:line` for every P0/P1 finding.

## 6-Pillar Pre-Launch Audit

1. **Release Reproducibility**:
   - Check `git status` and current branch—flag dirty/untracked production code immediately (CI/EAS builds from remote will miss uncommitted work!).
2. **Auth & Account Lifecycle (`Better Auth` / custom auth)**:
   - Password hashing, refresh token rotation/revocation, email verification, password reset flow, rate limits (note process-local vs distributed Redis!).
   - **Store Mandatory**: Working in-app account deletion (Apple Guideline 5.1.1(v) & Google Play Data Deletion), no dead `SOON` OAuth buttons, working Sign in with Apple if third-party social login is offered on iOS.
3. **Billing & Entitlement Safety (`Polar` / `Paddle` / `RevenueCat`)**:
   - Webhook cryptographic signature verification, idempotent event handling, tier gating enforced server-side (never client-only), working billing portal/cancel flow, no external web payment links for digital mobile features inside iOS/Android binaries.
4. **UGC, Media & Security Hygiene**:
   - File upload MIME + magic-byte validation, size limits, sanitized filenames; verify hidden/moderated UGC media is actually revoked or gated (not left live at public immutable URLs!).
   - In-app Report + Block user flows (Apple Guideline 1.2 for UGC apps), zero hardcoded secrets, HTTPS/TLS enforced, `TRUST_PROXY` configured behind reverse proxies.
5. **Legal, Privacy & Support Truthfulness**:
   - Real, reachable `/privacy`, `/terms` (and `/dmca` for media/UGC apps) + real support email/URL.
   - Audit privacy copy against actual telemetry/device IDs—flag any false "zero-PII" claim before App Privacy Nutrition Label review.
6. **Onboarding, Empty States & Operational Resilience**:
   - Test cold guest flow, empty states, dead buttons/links (`keepup://` on desktop web, dead Settings rows), and collector/cron failure alerting.

## Output Format
Issue an unmistakable top-line verdict (**🟢 GO** / **🟡 CONDITIONAL GO** / **🔴 NO-GO**), followed by prioritized **P0 Blockers**, **P1 Friction**, **Verified Solid Areas**, and handoff tickets for **🔴 Bolt**.
