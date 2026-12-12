---
name: playwright-e2e-and-mobile-qa
description: >-
  Vera and Bolt's end-to-end testing skill inspired by skills.sh (playwright,
  testing) and obra/superpowers. Use when writing Playwright E2E tests for
  Next.js apps, designing critical-path smoke suites, or verifying Expo mobile
  flows before public releases.
---

# Playwright E2E & Mobile Critical-Path Testing

Focuses solo-founder testing effort on the **5–8 revenue- and trust-critical flows** that break launches—not brittle 100% UI snapshot coverage.

## 1. The Mandatory Solo-Founder Smoke Suite
Before any public release, cover these exact journeys:
1. **Cold Visitor → Landing**: Page loads with 0 console/page errors, primary CTA resolves (no dead `keepup://` or 404s), `/privacy` & `/terms` return HTTP 200.
2. **Auth Lifecycle**: Sign up → sign out → sign in → invalid password rejected cleanly → protected route redirects unauthenticated users.
3. **Core "Aha!" Loop**: Create/read/update the app's primary entity and confirm persistence across a hard page reload (`page.reload()`).
4. **Quota & Billing Gate**: Hitting free quota surfaces the upgrade CTA cleanly; server enforces the limit even on direct API requests; Polar/Paddle webhook handler passes signature verification & idempotency unit tests.
5. **Account Deletion**: In-app delete account succeeds and invalidates active session tokens immediately.

## 2. Anti-Flake Playwright Rules
- Locate elements by accessible role/label (`getByRole`, `getByLabel`, `getByText`) or explicit `data-testid`—NEVER brittle CSS class chains or `nth-child`.
- Never use `page.waitForTimeout(3000)`—wait on deterministic web-first assertions (`await expect(locator).toBeVisible()`) or API response promises.
- Isolate test state (seeded test user/DB or PGlite/Docker Postgres) and assert zero uncaught `pageerror` events.

## 3. Expo / React Native Pre-Release Smoke Checklist
- Verify cold start (no flash of mismatched background), guest flow + first-run gestures, offline/slow-network graceful error state, deep-link routing, and clean build via `eas build` preview profile before store submission.
