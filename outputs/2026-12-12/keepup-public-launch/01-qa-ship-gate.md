# KeepUp — Ship-Gate QA & App Store Compliance Audit

- **Auditor:** 🟢 Vera (QA & Support Bot) — Ship-Gate QA
- **Date:** 2026-12-12
- **Target:** `/home/kedwan/Projects/keepup` (read-only audit; no files in the repo were edited)
- **Scope inspected:** `README.md`, `docs/production-readiness.md`, `apps/mobile` (config, auth/guest/moderation stores, services, key screens/components), `apps/api/src` (app/auth/OAuth/guest/media/moderation/feed/telemetry/intel, schema, Dockerfile), `landing/` (index, README, showcase), `.github/workflows`, `docker-compose.yml`, `.env.example` (the real `.env` was **not** read), `tools/collect/README.md`, `todo.md`, git status.
- **Method:** static code/config audit + git working-tree inspection. No signed build was run, no device/emulator pass was made, and no production environment was accessed — anything requiring those is listed as a required checklist item, not assumed passing.

---

## Verdict: 🔴 NO-GO for public launch / store submission today

The Stage-1 code (real accounts, guest quotas, moderation, media upload) is a large step up from the anonymous prototype the docs still describe, and several security basics are genuinely good (see "What's already solid"). But the launch candidate as it currently sits **cannot be reproduced, has dead legal links, ships dead sign-in buttons that a reviewer will tap first, and publishes user content instantly with a 4-phrase filter and a curl-only admin tool.** Fix the P0s below, then re-audit the exact release SHA.

---

## P0 — Blockers before public users / App Store / Play review

### P0-1 · The entire Stage-1 launch core is uncommitted — there is no reproducible release candidate
- `git status` on branch `refactor/fastify-drizzle-monorepo`: HEAD is `916e3ca` (2026-12-09, "Polish browsing…"), and **every Stage-1 file is modified or untracked**, including `apps/api/src/authRoutes.ts`, `guestRoutes.ts`, `moderation.ts`, `media.ts`, `oauth.ts`, `feedRoutes.ts`, migrations `0003`/`0004`, the whole mobile auth/guest/moderation layer (`store/auth.ts`, `GuestLockedTab.tsx`, `AuthGateModal.tsx`, `ReportSheet.tsx`, `secureStorage.ts`, `deviceIdentity.ts`, …), `.maestro/`, and the entire `landing/`.
- Consequence: CI (`.github/workflows/ci.yml` runs on push/PR) and any EAS/cloud build from the remote **do not contain the app being audited**. A local build would silently differ from a clean-checkout build.
- **Fix:** commit + push the Stage-1 set as one reviewed unit, tag the release SHA, and re-run compile/lint/tests + a clean-checkout EAS build from that SHA. No store submission from a dirty tree.

### P0-2 · Privacy / Terms / DMCA / support surfaces are dead ends
- Legal URLs default to `https://keepup.app/privacy|terms|dmca` in `apps/mobile/app/config/features.ts:10-14` (overridable via `EXPO_PUBLIC_PRIVACY_URL` etc., but no EAS production values are evidenced).
- `landing/` contains **no such routes**: it is a single-page showcase (`landing/src/showcase/index.tsx`, footer at lines 205–212 has only `#top` and `keepup://` links — no privacy, terms, support, or contact link anywhere). `landing/public/` contains only `launch-art/`.
- Live check at audit time: `GET https://keepup.app/privacy` and `/terms` both failed with a transport error (this audit could not confirm the domain serves anything; that itself needs resolving — ownership/DNS/TLS).
- There is **no support URL or contact email anywhere in the app**: a repo-wide grep finds no `support@`/`mailto:` in mobile; the Profile "Legal & Safety" card (`ProfileScreen.tsx:1426-1463`) offers only Privacy/Terms/DMCA pills, and the DMCA pill (a11y label "Open DMCA and contact", line 1453) just opens the same unverified `/dmca` URL.
- Review impact: Apple Guideline 5.1.1 (privacy policy required, must be functional), Play Data Safety + store-listing support-contact requirements. A reviewer tapping Privacy Policy in Profile (lines 1429–1439) and landing on a dead page is a near-certain rejection path.
- **Fix:** publish real Privacy, Terms, DMCA **and a Support page with a monitored contact** (the landing domain is the natural host: `/privacy`, `/terms`, `/dmca`, `/support`), set the three `EXPO_PUBLIC_*_URL` values in the EAS **production** environment, and verify every link from a release build on a real device.

### P0-3 · Apple / Google sign-in buttons are non-functional placeholders
- `AuthGateModal.tsx:126-138`: `handleOAuthPress` only sets a notice — "activates once OAuth client keys are configured on the server…" or, if the server reports configured, "wire your native OAuth client ID in apps/mobile/.env.local to launch the native sheet." Both buttons render at equal prominence (lines 239–270, tagged "SOON" when unconfigured).
- There is **no native client at all**: `apps/mobile/package.json` has no `expo-apple-authentication`, Google Sign-In, or `expo-auth-session` dependency, and `loginWithOAuth()` (`store/auth.ts:553-571`) is never called from any UI. The server verifier is real (`apps/api/src/oauth.ts` — JWKS, RS256, audience/issuer checks) but unreachable from the app.
- Review impact: dead primary buttons at the top of the auth sheet = Guideline 2.1 (incomplete/broken app). Additionally, *if* Google sign-in is offered without a working Sign in with Apple, Guideline 4.8 is triggered; the current "SOON" slots satisfy neither path.
- **Fix (pick one, deliberately):** (a) ship **email-only** and hide both OAuth buttons entirely — with no third-party login offered, 4.8's Apple-offer mandate is not triggered; or (b) fully implement native Apple + Google (both, Apple primary on iOS), configure `GOOGLE_*_CLIENT_ID` audiences (`oauth.ts:51-60`) + `APPLE_CLIENT_ID`, and test real ID tokens incl. Apple's private-relay emails. Do not submit the current placeholder state.

### P0-4 · UGC publishes instantly, media takedown doesn't revoke URLs, moderation ops are curl-only
- `PUT /api/fresh/:id` (`app.ts:300-344`) runs `checkSubmissionSafety` — which is **four regexes** (`moderation.ts:19`: csam/child-porn/kill-yourself/swatting phrases) — then `syncSubmissionToPosts` inserts with `status: "published"` (`feedRoutes.ts:230`). Harassment, spam, gore, sexual content, slurs, and scams all publish immediately.
- Media: `GET /api/media/:id` (`media.ts:259-276`) serves any uploaded image forever with `Cache-Control: public, max-age=31536000, immutable` and **no status/owner check** — hiding a post via moderation does not unpublish its media URL.
- Moderation tooling: auto-flag at ≥3 open reports flips a post to `pending` (`moderation.ts:75-82`), and an admin can approve/hide/remove only via `POST /api/admin/moderation/:postId` with an `x-admin-key` header (`moderation.ts:162-185`). There is no dashboard, queue, alert, or SLA. In-app report/block *does* exist and is decent (`ReportSheet.tsx`, store `moderation.ts` hides locally first) — credit where due — but Apple Guideline 1.2 (UGC) requires objectionable-content filtering **plus** flagging, blocking abusive users, a published contact method (see P0-2), and timely response. Only the middle two are partially met, and only for signed-in users.
- **Fix for launch:** put new UGC (+media) into `pending` pre-moderation until at least a staffed queue exists, *or* explicitly accept the risk in writing with a named on-call owner, alerting on new reports, and a response SLA. Either way: media GET must 404 for non-published content, expand the pre-publish filter beyond 4 phrases, and give the admin action a minimal queue UI (even a protected web page) — a founder debugging curl at 2 a.m. is not an ops plan.

### P0-5 · No email verification and no password recovery — accounts are unrecoverable
- Auth surface is register/login/refresh/logout/OAuth (`authRoutes.ts`) — a grep across `apps/` finds **no forgot-password, reset, or email-verification flow** on client or server.
- Consequences: a typo'd signup email creates a permanently locked account (email is the unique login key, `schema.ts:19`); a forgotten password = lost account, lost handle/identity, and a support ticket nobody can action (no admin reset route exists either).
- **Fix:** add a reset flow (single-use expiring token, anti-enumeration responses, rate limits — the existing `sameSecret`/hash plumbing in `auth.ts` supports this) before public signup is marketed. Email verification is strongly recommended at the same time. If launch slips, consider OAuth-only accounts so there is no password to lose.

### P0-6 · No evidenced production deployment; the runbooks describe the old app
- `docs/production-readiness.md` still describes the pre-account architecture (anonymous write-session capability, "does not add user accounts", lines 3, 7) and `README.md:50` still says the API is "without account authentication." Neither documents the new required secrets (`AUTH_SECRET`, `GOOGLE_*`, `APPLE_CLIENT_ID`, R2 vars, `ADMIN_API_KEY` moderation use) — only `.env.example:24-44` partially does.
- `docker-compose.yml:20-25` passes only `WRITE_SESSION_SECRET` (accepted as fallback at `app.ts:103-107` if ≥32 chars) plus CORS/ADMIN/SENTRY — OAuth and R2 settings silently fall back to disabled local media in a Docker deploy.
- The doc itself admits unexecuted validation: Docker "has not been executed" in the authoring environment (line 45); CI's docker-smoke job only *builds* the image (`ci.yml:44-50`) — it never runs compose, migrations, or `/ready` against Postgres. Signed Android/iOS builds, crash capture, load test, backup-restore and rollback drills are all listed as still outstanding (line 45), and ML Kit translation activation needs a native rebuild (`todo.md:75-83`).
- **Fix:** deploy the exact release SHA to staging (TLS + proxy as in prod), run the checklist below end-to-end (fresh-DB migrate → seed → register → post → upload → report → hide), and update both docs to the account-era architecture + env matrix. The mobile release already correctly refuses non-HTTPS/missing `EXPO_PUBLIC_API_URL` (`app/services/api.ts:29-32`, `app.config.ts:4-10`) — good — but that also means a misconfigured EAS env = dead app, so prove the production env values exist.

### P0-7 · Store privacy declarations don't match what the app actually collects
- Apple privacy manifest declares only `NSPrivacyAccessedAPICategoryUserDefaults` (CA92.1) in `app.config.ts:23-30`, despite: SecureStore/MMKV/SQLite storage, a persistent device key derived from Android ID / an iOS-Keychain-surviving secret (`deviceIdentity.ts:88-114`), behavioural telemetry with server-bound `cohortId` and (when signed in) `userId`, dwell/scroll depth (`telemetry.ts:122-143`), Sentry, and on-device ML Kit translation downloads.
- Copy claims "Anonymous Trends Analytics / Zero-PII" (`ProfileScreen.tsx:1293-1299`) and "without personal data" (`GuestLockedTab.tsx:136-143`), but telemetry rows carry a persistent cohort ID (and user ID) — that is **pseudonymous personal data**, not anonymous/ZPII, under GDPR and both stores' labeling rules. Apple nutrition labels and Google Play Data Safety must declare: identifiers (device ID), usage data, diagnostics (Sentry), linked-to-account telemetry, retention, and deletion (API-side account deletion exists — P0-adjacent credit — but see P1 on retained pseudonymous rows).
- Android manifest (`apps/mobile/android/.../AndroidManifest.xml:3-7`, verify against the *merged release* manifest since `android/` is gitignored/generated) requests `RECORD_AUDIO`, `SYSTEM_ALERT_WINDOW`, and legacy `READ/WRITE_EXTERNAL_STORAGE` — no app code uses mic or overlay (grep: no matches). Trim to the photo-picker permission actually needed (`app.json:40-43`) or Play review will ask questions nobody can answer.
- Play also expects a web-based account-deletion initiation/request path when in-app account creation exists; the landing page has none (see P0-2).
- **Fix:** write the two data-safety declarations from the actual schema (`schema.ts` telemetry/guest tables), complete the Apple privacy manifest for the SDKs shipped, fix the "zero-PII" copy, and strip unused Android permissions.

---

## P1 — Onboarding, UX friction & collector reliability (fix before marketing the launch; several will draw review notes)

1. **Guest walls vs. promises.** Discover/Profile/Create tabs are fully locked for guests (`GuestLockedTab`), and Feed guests get 15 trends online / **3 cold-offline** (`packages/shared/src/auth.ts:5-8`, `FeedScreen.tsx:2189`). A slow API or first-launch-offline user hits a signup wall almost immediately — acceptable for conversion if intentional, painful if the API hiccups in the reviewer's region. Worse, the Profile lock screen promises a "**1,000 KUP starter balance**… wallet" (`GuestLockedTab.tsx:26-32`) while `FEATURES.MARKET = false` (`config/features.ts:6-8`) hides portfolio/trading/holders everywhere (`ProfileScreen.tsx:631`, `FeedScreen.tsx:548`, `MemeDossier.tsx:140`, `TrendsScreen.tsx:382`). Signed-up users will find no wallet. Align copy with the shipped feature set (Guideline 2.3.1 accurate metadata applies in-app too).
2. **Dead Profile rows.** Share / Rate KeepUp / Privacy+data rows all do `onPress={() => buzz()}` and nothing else (`ProfileScreen.tsx:1316-1337`). Wire Share/Rate to real actions (store-review prompt only via platform APIs, share sheet) or delete the rows. `openLinkInBrowser` also swallows failures silently in production (`openLinkInBrowser.ts:12-14`), so a bad legal URL looks like a dead button — add a user-visible fallback.
3. **Onboarding completion is fire-and-forget.** `closeOnboarding` swallows profile-update failures (`.catch(() => undefined)`, `store/auth.ts:603`) — offline users may see onboarding repeatedly. Queue it with the existing outbox pattern instead.
4. **Silent local-only media fallback.** In Create's attach flow, a failed upload silently keeps the local URI (`CreateScreen.tsx:144-147`) — the user believes it's attached/published when it's device-local only. Surface the "local preview only" state the server docs describe. Similarly the landing claims users can "drop a remix with your own **clip**" (`landing/src/showcase/index.tsx:193-196`) but uploads are images/GIF only (`media.ts:18-23`, picker `mediaTypes: ["images"]`).
5. **Token storage fallback.** `secureStorage.ts` falls back to plain MMKV/SQLite when the SecureStore native module is absent (lines 47–83), and the device secret is mirrored to plain storage (`deviceIdentity.ts:110`). Fine for dev-client gaps; must verify the *release* binaries actually link SecureStore, and decide explicitly whether the web export (which would hold refresh tokens in web storage) is in launch scope.
6. **Account deletion completeness.** API deletion cascades sessions/OAuth/reports/blocks and nulls telemetry `userId` (`authRoutes.ts:628-640`, `schema.ts`) — good. But `submissions.authorUserId`/`posts.authorUserId` become null while the submission **body keeps the original `authorId`**, which `/api/fresh` falls back to (`app.ts:285-287`) — a deleted user's handle can persist on their old posts. Scrub body author fields on delete, and state retention honestly in the privacy policy (posts retained anonymously? cohort telemetry kept?).
7. **Rate limits are process-local** (admitted in `production-readiness.md:7,49`): multi-replica deploys multiply allowances and restarts reset guest-IP device caps (`guestRoutes.ts`). Document "single replica until shared store" as a hard launch constraint, or put limits at the edge.
8. **Intel/B2B API surface is launch scope-creep.** `/api/v1/intel/*` with provisionable keys is registered in the consumer app (`app.ts:394`, `intel.ts`) and key creation is a CLI script. Decide explicitly: disable in the public deploy or accept the support/privacy questions (B2B sharing vs. "zero-PII" copy). Ensure no keys exist in the prod DB by accident.
9. **Collector reliability is silent-failure-shaped.** The 2-hour trends cron writes **directly to the production DB** from GitHub Actions secrets (`.github/workflows/trends-cron.yml:31-42`) with no concurrency guard and no freshness alarm; sources "skip gracefully" on failure (`tools/collect/README.md:27-28`) — a green workflow can mean an empty/stale feed (Reddit 403 already observed, `production-readiness.md:41`; Bluesky "may 403", collect README:15). The editorial collector additionally depends on a manual agent-lore import into `feed.generated.ts` (stubs ship when lore is missing, README:66,71) and hotlinked external cover images that can rot or hotlink-block. **Add:** alerting on max-snapshot age + per-source success counts, a dead-image sweep, and a manual-runbook for "feed empty at 9 a.m."
10. **Empty-DB reseed footgun.** `ensurePostsCatalogSeeded` (`feedRoutes.ts:67-112`) silently re-inserts the bundled catalog as published/verified whenever the posts table is empty — a prod DB mishap would resurrect stale content instead of failing loudly. Gate seeding to dev/test or log/metric it loudly in prod.
11. **Release pipeline loose ends.** `eas.json` submit profile is `{}` (manual store submission; no App Store Connect config), OTA updates are disabled in the manifest, there is no Sentry source-map upload config or signed-build crash test (`production-readiness.md:36`), and the five Maestro flows (`.maestro/flows/`, including report-and-block) are not wired into CI. Dependency audit showed 31 moderates / 0 high at doc time (line 47) with CI gating `high` (`ci.yml:43`) — re-run at the release SHA.
12. **Landing page conversion/compliance gaps.** `landing/index.html` has title+description only — no OG/Twitter cards, canonical, `robots.txt`, or sitemap (`landing/public/` is just `launch-art/`); CTAs point at the `keepup://` scheme (lines 99, 173, 209–211), which does nothing for desktop/no-app visitors, and there are no App Store/Play links. For launch distribution this is the front door: add OG tags, store badges/deep links with a sane fallback, and the legal/support footer from P0-2.

---

## What's already solid (keep, and say so in the store listing)

- Password hashing with scrypt + constant-time dummy verification for unknown emails (`auth.ts:43-75`); HMAC access tokens, 15-min access TTL, refresh-token rotation with **family-wide revocation on reuse** (`authRoutes.ts:408-478`); guest tokens scoped to quotas with row-locked consume transactions (`guestRoutes.ts:120-177`).
- In-app **account deletion** with confirmation + cascade (`authRoutes.ts:628-640`, `ProfileScreen.tsx:1394-1421`); report-hides-immediately + block author (`ReportSheet.tsx`, `store/moderation.ts`); server-owned timestamps/verified flags and strict Zod contracts rejecting unknown fields/unsafe URLs.
- API hardening: Helmet, explicit CORS origins (wildcard rejected), body limits, global + per-route rate limits, sanitized 500s (Drizzle params redacted, `app.ts:214-236`), `/ready` DB check, non-root Docker image with healthcheck.
- Media upload validates magic bytes against declared MIME (`media.ts:34-51`) — disguised HTML/script uploads are rejected; presigned R2 path exists with a sane local fallback.
- Mobile release build enforces HTTPS API URL; production hides raw error details (`FeedScreen.tsx:1784`); `android:allowBackup: false`.
- CI definition is real (compile, lint, unit + real-Postgres server tests, web bundle, high-severity audit gate); Maestro flows exist for launch/feed/discover/create/report-block.

---

## Concrete pre-launch QA checklist (all must pass on the tagged release SHA)

### A. Release candidate hygiene
- [ ] Stage-1 tree committed, pushed, tagged; `git status` clean; CI green on that SHA from a clean checkout.
- [ ] EAS production build produced **from that SHA** (Android AAB + iOS IPA/TestFlight), version/build numbers confirmed in-store consoles; merged Android manifest inspected for permissions (P0-7).
- [ ] Signed-build smoke: cold launch, kill-network launch (bundled feed renders), Sentry test crash received with symbolication.

### B. Auth & account lifecycle (real device, both platforms)
- [ ] Register with typo'd email → caught by confirmation/verification before lockout; duplicate email → friendly error, no enumeration leak beyond current 409.
- [ ] Wrong password ×N → generic error, rate-limit engages; login timing indistinguishable for unknown email.
- [ ] Refresh-token reuse (replay old token) → whole family revoked, other sessions die.
- [ ] **Password reset**: request → email arrives → token works once, expires; unknown-email request → same response shape.
- [ ] OAuth (if shipped per P0-3 decision): Apple hide-email relay sign-up, Google sign-up, account-linking by verified email, unlink not required but avatar fallback sane; if not shipped: buttons absent from the build.
- [ ] Guest quotas: 15th/16th trend, remix cap, concurrent double-tap consume race, IP device cap (5/24h), offline cold-start receipt path, logout does **not** reset quota.
- [ ] Delete account → logged out, local tokens gone, re-login with same email impossible, old posts anonymized (no persisted handle), media URLs for deleted-user content behave per policy.
- [ ] Token storage: on release build, refresh token is in Keychain/Keystore (not the MMKV fallback) — verify by inspecting storage keys.

### C. API / env / secrets
- [ ] Production env matrix from `.env.example` proven present: `AUTH_SECRET` (≥32 random, or `WRITE_SESSION_SECRET` fallback intentionally), `DATABASE_URL` with TLS, `CORS_ORIGIN` explicit prod origins, `ADMIN_API_KEY` set (or moderation disabled), `TRUST_PROXY` correct for the ingress, R2 vars if R2 is the media path.
- [ ] No `EXPO_PUBLIC_*` secret leakage: grep the release JS bundle for admin/signing secrets; `EXPO_PUBLIC_API_URL` is the real HTTPS prod URL in EAS production env.
- [ ] Fresh-DB drill: compose/migrate from empty Postgres → `/ready` green → seed intentional → register/post/report flow works. Backup → restore drill timed. Rollback (previous image + migration notes) rehearsed.
- [ ] Load sanity: feed/trends under concurrent load; DB pool (`DB_POOL_MAX`) vs. managed-Postgres connection budget documented for the actual replica count.

### D. UGC & moderation ops
- [ ] Post flagged content (spam, slur, gore text, NSFW image via upload): pre-publish filter/queue catches or holds it per P0-4 decision.
- [ ] Upload a PNG renamed `.jpg`, an HTML file as image, a 10 MB+ file, a GIF: rejected appropriately; valid GIF publishes.
- [ ] Report flow: guest (auth gate), signed-in report hides locally instantly, 3 distinct reporters auto-flag, admin hides → post 404s in feed **and** its media URL 404s, block author hides all their posts across feed/fresh.
- [ ] On-call owner + alert channel for new reports tested with a synthetic report; response SLA written down.

### E. Legal & store compliance
- [ ] `https://keepup.app/privacy`, `/terms`, `/dmca`, `/support` return 200 with real content; every in-app legal pill opens the right page on a release build; support contact monitored (test message answered).
- [ ] Apple: privacy nutrition label + manifest match actual collection (device ID, telemetry incl. cohort/user linkage, Sentry diagnostics, photos); age-rating questionnaire answered for UGC/social/news (expect: social networking + user-generated content declarations); demo account/instructions for review (self-serve signup works on prod API from review-region IPs, or provide credentials + notes; guest feed browseable without login).
- [ ] Google Play: Data Safety section matches Apple label; account-deletion web URL live; target-audience declaration excludes children handling; photo permission declaration matches picker-only use.
- [ ] Screenshots/metadata accurate to shipped features (no KUP wallet/trading imagery while `MARKET=false`; no "video clip" claims for image-only uploads).

### F. Mobile device QA matrix
- [ ] Devices: latest Android + low-end Android, current iOS + one older iOS; small/large screens; dark mode follows `userInterfaceStyle: automatic`.
- [ ] Flows (Maestro equivalents run manually if not automated in CI): cold launch → feed swipe → dossier → guest lock at cap → signup → onboarding completes (offline too) → create post with photo (permission deny + grant paths) → offline create → reconnect outbox sync → discover search → report + block.
- [ ] Accessibility spot-check: all icon buttons labeled (spot-checked files pass), dynamic type large-text doesn't clip auth sheet, reduced-motion respected.
- [ ] Performance: feed scroll jank/memory on low-end device, image cache behavior, translation model download consent + offline fallback (`todo.md:75-83`).

### G. Landing & collector
- [ ] Landing: OG/Twitter cards render in a link-preview debugger, store CTAs work/fallback on desktop, legal/support footer links live, no `keepup://` dead-ends for web visitors.
- [ ] Collector: per-source dry run (all 13 + trends cron sources) with success counts logged; stale-feed alert fires when snapshots age past threshold (simulate by pausing cron); dead-cover-image sweep report clean or photos self-hosted.
- [ ] Prod DB content audit: seeded catalog is the intended catalog (P1-10), no test-stage1 fixtures, no intel keys provisioned unless B2B launch is intentional.

### H. Observability & launch-day
- [ ] Dashboards/alerts live: `/ready`, API 5xx + latency, DB pool saturation, collector freshness, crash-free sessions, signup/report funnels.
- [ ] Rollback triggers written down (crash-free threshold, 5xx threshold) with owner empowered to halt rollout; staged rollout % plan for Play/App Store phases.

---

## Bottom line

**P0 order of attack:** commit the candidate (P0-1) → publish legal/support pages (P0-2) → decide and implement-or-remove OAuth buttons (P0-3) → moderation queue + media takedown (P0-4) → password reset (P0-5) → staging deploy + docs rewrite (P0-6) → store data declarations (P0-7). Then run the checklist above on the tagged SHA and re-audit. Ship-gate remains **closed** until every P0 box is checked with evidence, not intentions.
