# KeepUp — Local → Live Public Production: Deployment & Release Guide

**Status:** Read-only inspection of `/home/kedwan/Projects/keepup` (no files edited there).
**Date:** 2026-12-12 · **Author:** 🔴 Bolt (Coder Bot), Release Engineer
**Scope:** Cheapest credible public launch for a solo dev. Every cost below is launch-tier/free-tier unless marked one-off store fees.

> **Current app identifiers (verify availability before spending):**
> Android package `com.keepup`, iOS bundle ID `com.keepup`, scheme `keepup`,
> assumed domain `keepup.app` (hard-coded legal defaults in
> `apps/mobile/app/config/features.ts`: `https://keepup.app/privacy|terms|dmca` — these pages do **not** exist yet, see §6).

---

## 0. What you are actually deploying (inspected, not assumed)

| Piece | Reality in the repo | Deploy implication |
| :--- | :--- | :--- |
| API | Fastify 5 + Drizzle + `pg`, Node ≥22.13, entry `apps/api/dist/index.js`, `GET /health` + DB-backed `GET /ready` | Single container behind a TLS proxy. `Dockerfile` already builds it (multi-stage, non-root `node` user, healthcheck on `/ready`) |
| DB | PostgreSQL 16, Drizzle migrations in `apps/api/drizzle/` (0000–0004), advisory-lock serialized migrator | One migration owner at release time; migrations folder ships inside the image |
| Compose | `postgres:16-alpine` (no public port) + `api` bound to `127.0.0.1:3000` only | Already correct shape: **you must add the TLS proxy in front** — Compose alone is not public-ready |
| Telemetry rollup | `tools/trends/rollup-telemetry.ts`; runs every 15 min via GitHub Actions (`.github/workflows/telemetry-rollup.yml`), or locally inside the API when `KEEPUP_LOCAL_ROLLUP=1` | Keep the $0 GitHub cron **or** move to host cron (§2) — not both against prod |
| Trends collector | `tools/trends/collect-trends.ts` (`trends:collect` / `trends:backfill`), every 2 h via GitHub Actions (`trends-cron.yml`), writes `trendingTopics` + `trendSnapshots` directly to Postgres | Needs a `DATABASE_URL` GitHub can reach → drives the DB choice in §2 |
| Editorial collector | `tools/collect/` (13 sources) — **manual/local**, regenerates `packages/shared/src/feed.generated.ts` | Not a production service. Run locally when you want a content refresh, then rebuild/redeploy |
| Mobile | Expo SDK 58 / RN 0.88, EAS profiles `development`/`preview`/`production` (production: `autoIncrement`, Android `app-bundle`) | Release builds are **blocked by design** until `EXPO_PUBLIC_API_URL` is an HTTPS URL in the EAS production env (`app.config.ts`) |
| Landing | Separate Vite app in `landing/` (`npm run build` → static `dist/`) | Static hosting only; no server needed |
| Media | `apps/api/src/media.ts`: real R2/S3 SigV4 presigned PUT when `R2_*` env is set, otherwise base64 blobs stored **in Postgres** | Enable R2 before public signups or media will bloat the DB |
| Limits | Process-local rate limits + in-process LRU caches in `app.ts` | **Run exactly one API replica** until you add a shared store. Do not scale horizontally yet |

**Working-tree warning (Day 1 blocker):** the repo is currently on branch
`refactor/fastify-drizzle-monorepo` with a large dirty tree (modified API/mobile/shared
files, untracked `landing/`, migrations `0003`/`0004`, auth/guest/media/moderation
modules). Production must be built from a **clean, committed, tagged** tree — never
from this dirty checkout. CI (`.github/workflows/ci.yml`) already gates compile, lint,
Jest, real-Postgres server tests, web bundle, and a Docker build smoke test.

---

## 1. Recommended architecture (cheapest that is actually public-safe)

```
                         ┌─────────────────────────────────────────────┐
  keeps.app (apex) ──────▶│ Cloudflare Pages (free) — landing/dist     │
  www.keepup.app ────────▶│  + /privacy /terms /dmca static pages (§6) │
                         └─────────────────────────────────────────────┘
  api.keepup.app ────────▶┌─────────────────────────────────────────────┐
  (DNS-only A record)     │ Hetzner CX22 VPS (~€4.15/mo, 2 vCPU/4 GB)  │
                         │  Caddy :80/:443  →  TLS (Let's Encrypt)     │
                         │    └─▶ api container 127.0.0.1:3000         │
                         │  postgres:16-alpine (Docker volume, private)│
                         │  nightly pg_dump → R2 bucket (off-box)      │
                         └──────────┬──────────────────────────────────┘
                                    │ DATABASE_URL (private to collectors*
  GitHub Actions ($0) ──────────────┘  *see DB decision below)
   • trends-cron      every 2 h        Sentry (free tier): api + mobile projects
   • telemetry-rollup every 15 min     UptimeRobot/BetterStack: ping /ready
  Cloudflare R2 (free ≤10 GB) ◀── media presigned PUTs from mobile
```

### 1.1 Hosting choices & monthly cost

| Component | Pick this | Cost | Why / alternative rejected |
| :--- | :--- | :--- | :--- |
| Domain | `keepup.app` at Cloudflare Registrar (or your current registrar) | ~$10–15/yr | Mobile legal defaults already assume `keepup.app`; confirm you own it Day 2 |
| VPS | Hetzner CX22 (Nuremberg/Falkenstein or Ashburn) | ~€4.15/mo | Cheapest sane VPS; Docker + Caddy fit easily. DO $6 Droplet is the fallback if you prefer its UX |
| DB | **Option A (recommended): Neon Postgres 16 free tier** for launch | $0 | GitHub Actions collectors can reach it over TLS; built-in PITR backups; no public DB port on the VPS. **Option B:** the compose `postgres` service on the same VPS ($0) — simpler networking, but then GH collectors **cannot** reach prod DB; you'd have to move both crons onto the VPS (host/systemd timers running the collector containers). Pick A unless you want Option B's cron move in Week 1 |
| TLS/reverse proxy | Caddy on the VPS | $0 | Automatic Let's Encrypt, `TRUST_PROXY` story is clean (below) |
| Landing | Cloudflare Pages | $0 | Static `landing/dist`; free CDN + custom domain |
| Media | Cloudflare R2 bucket `keepup-media`, public custom domain `media.keepup.app` | $0 ≤10 GB | Code already implements presigned PUT (`media.ts`); avoids base64-in-Postgres |
| Crons | GitHub Actions schedules already in repo | $0 | `trends-cron.yml` (2 h), `telemetry-rollup.yml` (15 min) — just add secrets |
| Errors | Sentry free tier ×2 projects (`keepup-api`, `keepup-mobile`) | $0 | Both sides already DSN-gated (`SENTRY_DSN`, `EXPO_PUBLIC_SENTRY_DSN`) |
| Uptime | UptimeRobot free (or Better Stack free) | $0 | Ping `https://api.keepup.app/ready` every 5 min |
| Stores (one-off) | Apple Developer $99/yr · Google Play $25 once | — | Unavoidable for public iOS/Android |
| **Total to run** | | **~€4–5/mo + domain** | Scales by bumping VPS size/Neon plan later; no re-architecture needed |

Rejected for Day 1: Fly.io/Render/Railway (per-service pricing + sleep/cold-start or
DB add-on costs exceed the VPS for this workload, and collectors + rollup complicate
the model), Kubernetes/anything (absurd at this scale), self-hosting Sentry/Postgres
backups onto the same single VPS with no off-box copy.

### 1.2 The one networking decision you must get right

- `api.keepup.app` → **DNS-only** (grey cloud) A record to the VPS. Caddy terminates
  TLS and proxies to `127.0.0.1:3000`.
- Set `TRUST_PROXY=true` **only** because Caddy is the sole ingress and the VPS
  firewall drops direct port-3000 traffic. Without it, `@fastify/rate-limit` keys on
  the proxy IP and every user shares one bucket. `docs/production-readiness.md`
  states the same condition.
- `CORS_ORIGIN=https://keepup.app,https://www.keepup.app` — explicit origins only;
  the app **throws at boot on `*`**. Native apps send no `Origin` and keep working.
- Postgres gets **no** public port in either option (compose service has none;
  Neon is TLS-only with a strong generated password). GitHub Actions reach Neon
  with the direct (non-pooled) connection string — see §4 on pooled vs direct.

---

## 2. Server runbook (Option A: VPS API + Neon; Option B deltas noted)

### 2.1 Provision (once, ~1 hour)

1. Create Hetzner account → CX22, install **Ubuntu 24.04**, add your SSH key only
   (disable password SSH in `sshd_config`).
2. Firewall (`ufw`): allow `22/tcp` (your IP if static), `80/tcp`, `443/tcp`; default deny inbound. Port 3000 and 5432 stay closed to the world.
3. Install Docker Engine + Compose plugin, `fail2ban` (SSH), unattended security upgrades.
4. Create Neon project → Postgres 16, database `keepup`. Save **both** connection strings:
   - *Direct* (`-pooler` suffix absent): migrations + GitHub collectors.
   - *Pooled* (`-pooler`): the long-lived API process (keeps the free-tier connection budget sane).
5. Create R2 bucket `keepup-media` + token (Object Read & Write, scoped to the bucket), custom domain `media.keepup.app` → bucket.
6. Sentry: create `keepup-api` and `keepup-mobile` projects; copy DSNs (mobile DSN is public; the Sentry **auth token for source-map upload stays in EAS/CI secrets only**).

### 2.2 Production files (on the VPS, never in git)

`/opt/keepup/` on the box: `docker-compose.prod.yml` (adapted from repo compose),
`Caddyfile`, `.env.prod` (`chmod 600`, owned by deploy user):

```
Caddyfile:
api.keepup.app {
    reverse_proxy 127.0.0.1:3000
    encode gzip br
    log { output file /var/log/caddy/keepup.log }
}
# api container env (in addition to what compose already sets):
NODE_ENV=production
HOST=0.0.0.0            # inside container only; compose still binds 127.0.0.1:3000 on host
PORT=3000
DATABASE_URL=<Neon pooled URL, sslmode=require>
WRITE_SESSION_SECRET=<32+ random chars>
AUTH_SECRET=<32+ random chars>        # app prefers AUTH_SECRET, falls back to WRITE_SESSION_SECRET
CORS_ORIGIN=https://keepup.app,https://www.keepup.app
ADMIN_API_KEY=<random>                # cache-bypass key; server-side only, never EXPO_PUBLIC_*
DB_POOL_MAX=20                        # ÷ replicas (1 replica ⇒ ≤20 is fine vs Neon pooled limits)
RUN_MIGRATIONS=false                  # migrations run as a release step (§4), not per-boot
TRUST_PROXY=true
SENTRY_DSN=<sentry api DSN>
# Media (R2) — required for real uploads; compose doesn't pass these yet, add them:
R2_ENDPOINT=https://<account-id>.r2.cloudflarestorage.com
R2_BUCKET=keepup-media
R2_ACCESS_KEY_ID=...
R2_SECRET_ACCESS_KEY=...
R2_PUBLIC_URL=https://media.keepup.app
R2_REGION=auto
# Optional collector sources (also GitHub secrets): YOUTUBE_KEY, REDDIT_CLIENT_ID/SECRET, GIPHY_KEY…
# Optional OAuth (buttons show "ready-slot" until set): GOOGLE_CLIENT_ID, GOOGLE_IOS_CLIENT_ID,
#   GOOGLE_ANDROID_CLIENT_ID, APPLE_CLIENT_ID
INTEL_K_ANON_MIN=20
```

> ⚠️ **Compose gap found during inspection:** the shipped `docker-compose.yml` only
> forwards `DATABASE_URL` (built from `POSTGRES_PASSWORD`), `WRITE_SESSION_SECRET`,
> `CORS_ORIGIN`, `ADMIN_API_KEY`, `SENTRY_DSN`./R2/OAuth/`TRUST_PROXY`/`RUN_MIGRATIONS`/
> `DB_POOL_MAX` are **not** passed through. Your prod compose must add them (Option B,
> self-hosted Postgres, is the one case where the shipped file works as-is).

Secret generation (per secret, store in your password manager + the host's secret store):

```sh
openssl rand -hex 32   # WRITE_SESSION_SECRET, AUTH_SECRET, ADMIN_API_KEY (each its own value)
```

### 2.3 First deploy & smoke test

```sh
# on the build machine, from a clean tagged tree:
npm ci && npm run compile && npm run lint:check && npm test -- --runInBand && npm run test:server
docker build -f apps/api/Dockerfile -t keepup-api:$(git rev-parse --short HEAD) .
# ship image to VPS (registry or docker save/scp for Day 1), then on VPS:
docker compose -f docker-compose.prod.yml up -d
curl -fsS https://api.keepup.app/health          # {"status":"ok"}
curl -fsS https://api.keepup.app/ready           # DB check must pass through TLS+Caddy
curl -fsS "https://api.keepup.app/api/trends?range=1D" | head -c 300
```

Then exercise from the **preview mobile build** (§5): sign-in/guest session, feed load,
one fresh post, one media upload, report/block a post. Production-readiness doc
explicitly lists this device pass as still outstanding — do it Day 5, before stores.

---

## 3. Landing page deploy

`landing/` is its own Vite app (not a root workspace): `npm ci && npm run build` →
serve `dist/` at the apex. Cloudflare Pages: connect the repo, build command
`npm run build`, output `dist`, root directory `landing`. Add custom domains
`keepup.app` + `www.keepup.app` (www → apex redirect).

Before store submission the apex must also serve **`/privacy`, `/terms`, `/dmca`**
(see §6) — Apple and Google both require a live privacy URL, and the app's legal
links already default to `https://keepup.app/privacy|terms|dmca`.

---

## 4. Database: migrations, backups, collectors

**Migrations (release step, single writer):**

```sh
DATABASE_URL=<Neon DIRECT url> npm run db:migrate   # root script: builds shared, runs @keepup/api migrate
```

- Run this **before** flipping the new API live, with a fresh backup taken (§4.1).
- Use the **direct** string for migrations/collectors: the migrator takes a
  `pg_advisory_lock` on a dedicated client (`apps/api/src/db/index.ts`), which pooled
  (PgBouncer transaction-mode) connections can break. The API runtime uses the pooled
  string with `RUN_MIGRATIONS=false`.
- Migrations ship in the Docker image (`apps/api/drizzle` is COPYed) and in git —
  review each SQL file before applying; `0001_production_indexes.sql` adds indexes
  only, but on a large live table schedule concurrent index builds off-peak.
- New migration flow: edit `apps/api/src/db/schema.ts` → `npm run db:generate` →
  commit SQL + `meta/` journal/snapshots together.

**Collectors wiring (GitHub secrets):** `DATABASE_URL` (direct), `YOUTUBE_KEY`,
`REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET` — all documented as optional/graceful-skip.
Dry-run first (`npm run trends:backfill` is the one-off Day-1 historical backfill via
workflow_dispatch → *Backfill: true*; normal `trends:collect` runs every 2 h;
`telemetry:rollup` every 15 min). Verify rows land (`trending_topics`,
`trend_snapshots`) and charts render in the preview app before enabling schedules'
trust. Watch Actions tab — a red cron is your collector-freshness alarm.
*(Option B only: disable these workflows and put systemd timers on the VPS running
`docker compose run --rm collector npm run trends:collect` etc.)*

### 4.1 Backups (do all three; each is ~10 minutes to set up)

1. **Neon PITR** (built-in): point-in-time restore for the launch window. Free tier retains a limited history — good for "undo a bad migration today", not archival.
2. **Nightly logical dump off-box:** host cron `pg_dump "$DIRECT_URL" | gzip | rclone copy - r2:keepup-backups/db/` (or `wrangler`/S3-compatible copy), 14-day retention lifecycle on the bucket. *Never* copy a live Postgres data directory.
3. **Restore drill (Day 3, non-optional):** restore last night's dump into a scratch
   database and boot the API against it. An untested backup is a hope, not a backup.
Media in R2 needs no DB backup; local-fallback uploads (if R2 unset) live as base64 in
Postgres — another reason R2 goes live before public signups.

### 4.2 Minimal monitoring / error tracking

| Signal | Tool | Alert |
| :--- | :--- | :--- |
| API/DB down | UptimeRobot/BetterStack free → `GET https://api.keepup.app/ready` q5m | Email/push on failure |
| Crashes (server) | Sentry `keepup-api` via `SENTRY_DSN` | New issue + >threshold spike |
| Crashes (mobile) | Sentry `keepup-mobile` via `EXPO_PUBLIC_SENTRY_DSN` (DSN-gated in `crashReporting.ts`; still TODO: source-map/symbol upload + a test crash from a signed build) | Crash-free sessions drop |
| Collector freshness | GitHub Actions failure emails + weekly eyeball of `trend_snapshots.max(captured_at)` | Cron red >1 run |
| Host health | `docker ps` healthcheck (`/ready`), disk >80% check, journald/Caddy logs | Manual daily in launch week; add a $0 healthchecks.io-style cron ping later |

Process-local rate limits and caches mean **one API replica**; if the VPS dies you
restore from dump + redeploy the tagged image (documented RTO ~30 min solo-dev).
That is acceptable for launch; horizontal scale = shared rate-limit store first.

---

## 5. Mobile: EAS Build & Submit (TestFlight + Play internal → public)

Current state: `eas.json` has `development`/`preview`/`production`
(`environment: production`, `autoIncrement: true`, Android `app-bundle`);
**`submit.production` is empty `{}`** and `app.json` has **no `extra.eas.projectId`** —
both are filled in during `eas init`/submit setup below. Native `android/`/`ios/`
folders exist locally but are gitignored; EAS cloud builds prebuild from
`app.json` + plugins, so all native config must live in `app.json`/plugins (it does:
icons, splash, image-picker permission, ProGuard/R8, privacy manifest stub in
`app.config.ts`).

### 5.1 One-time store & EAS setup (Day 2–4, some waits are external)

1. **Apple Developer Program** ($99/yr) + **Google Play Console** ($25) — enroll Day 2; approvals can take 24–48 h.
2. On Play Console create app **`com.keepup`**; on App Store Connect create app
   **`com.keepup`** (bundle ID). Confirm neither ID is taken — if taken, change both
   `app.json` IDs + scheme consequences *before* first build (renaming later is painful).
3. `npm i -g eas-cli` → `eas login` → in `apps/mobile`: `eas init` (writes `projectId`).
4. `eas credentials` — generate Android keystore (EAS manages it) and iOS certs/profile interactively (you'll log into Apple/Google in the browser; that's an approval-gated step, do it yourself).
5. **EAS environment variables** (production env; Dashboard → EAS → Env vars, or CLI):
   - `EXPO_PUBLIC_API_URL=https://api.keepup.app` ← production build **fails without it** (HTTPS enforced) — this is your friend.
   - `EXPO_PUBLIC_SENTRY_DSN=<mobile DSN>` (public DSN is safe to embed).
   - `EXPO_PUBLIC_PRIVACY_URL / TERMS_URL / DMCA_URL` only if not on `keepup.app` (§6).
   - Sentry **auth token** (for source maps) as a *non-public* EAS/CI secret only.
6. Play service account: Console → API access → create service account → grant
   "Release apps to testing tracks" → download JSON key → store in
   `eas submit` config path on your machine / EAS secret files. **Never commit it.**

### 5.2 Build & test tracks

```sh
# from apps/mobile, on the clean tagged tree:
eas build --profile preview --platform android   # APK for sideload/internal testers
eas build --profile preview --platform ios --latest # simulator/device internal build
eas build --profile production --platform android # .aab (auto-increments versionCode)
eas build --profile production --platform ios     # TestFlight build
```

- **Android:** `eas submit --platform android --latest` → Play Console **Internal testing**
  track → add tester emails → testers install from the Play link. (First submit
  uploads the AAB + creates the listing; fill store listing, privacy URL, data-safety
  form — data-safety must match reality: anonymous/guest + account data, Sentry crash data.)
- **iOS:** `eas submit --platform ios --latest` → App Store Connect → **TestFlight**
  internal testers first, then external (Beta App Review). Trigger a test crash in the
  signed build and confirm it lands in Sentry before going further.
- Smoke the real flows on both stores' test builds: auth/guest, feed, trends charts,
  fresh post + offline outbox retry (airplane-mode queue → reconnect), media upload to
  R2, report/block, legal links open. This is the device pass the readiness doc lists as outstanding.
- Note: no `expo-updates`/OTA plugin is configured (`updates.fallbackToCacheTimeout: 0`
  only) — JS fixes after submission need a **new store build**. Budget rebuild time accordingly.

### 5.3 Going public

- Play: Internal → Closed testing (optional, ≥14 days only if you later target
  production-access rules for new personal accounts — check your account type) →
  **Production staged rollout 10% → 50% → 100%** over 2–3 days, watching Android
  vitals + Sentry crash-free rate.
- iOS: TestFlight external → **App Store phased release** (7-day ramp), watching
  crash-free sessions in App Store Connect/Sentry.
- Only after both are live: point landing store buttons at the real store URLs
  (landing currently links the `keepup://` scheme and distributes no APK — add the
  Play/App Store badges Day 7).

---

## 6. Pre-launch blockers checklist (from repo inspection)

- [ ] **Legal pages live:** `/privacy`, `/terms`, `/dmca` on `keepup.app` (§3) — store review will reject without a privacy URL; app links default there.
- [ ] **Clean tagged release commit** (dirty tree §0) + CI green (`compile`, `lint:check`, Jest, `test:server`, web bundle, Docker smoke).
- [ ] **`npm audit` review:** readiness doc notes 31 moderate findings, 0 high/critical (build tooling) — re-run, accept consciously.
- [ ] **R2 media env wired in prod compose** or uploads silently fall back to Postgres base64.
- [ ] **Anonymous-posting abuse controls:** writes require a signed guest/user capability + rate limits exist, but posting is still anonymous/unverified — moderation routes exist (`moderation.ts`, report/block in app); staff the report queue during launch week.
- [ ] **Sentry release test:** signed-build test crash appears in both projects; source-map upload configured.
- [ ] **Restore drill passed** (§4.1) and a **rollback image tag** kept from the previous deploy.
- [ ] `EXPO_PUBLIC_API_URL` set in EAS production env *before* the production build (build hard-fails otherwise — good).

---

## 7. Ordered Day-1 → Day-7 sequence

| Day | Do (in order) | Exit criteria |
| :--- | :--- | :--- |
| **1 — Freeze** | Re-run full CI locally (`compile`/`lint`/`test`/`test:server`/`bundle:web`), `npm audit`; commit everything intentional (incl. migrations 0003/0004, `landing/`) on a release branch; tag `v1.0.0-rc1`. Replace the root `keepup-release.apk` habit — production Android ships as the EAS `.aab` only | Clean tree, green CI, tag exists |
| **2 — Accounts & infra** | Enroll Apple ($99) + Google Play ($25); confirm `keepup.app` + register/point DNS; create Hetzner CX22, Neon project, R2 bucket + `media.keepup.app`, Sentry ×2 projects; create repo/GitHub + EAS secrets inventory (§8) | Accounts pending/active; all infra provisioned |
| **3 — Backend live** | VPS hardening + Docker/Caddy; write prod compose + `.env.prod` (§2.2); **backup → migrate (direct URL) → deploy API → smoke `/health` `/ready` `/api/trends` through TLS**; run restore drill; point UptimeRobot at `/ready`; deploy landing to Cloudflare Pages with legal pages (§6) | `https://api.keepup.app/ready` green from the internet; restore proven |
| **4 — Collectors & media** | Add GitHub secrets (`DATABASE_URL` direct, `YOUTUBE_KEY`, `REDDIT_*`); run `trends:backfill` once (workflow_dispatch), then enable 2 h/15 min schedules; verify topics/snapshots; enable R2 env + test a presigned upload end-to-end | Fresh snapshots <2 h old; media URL serves from `media.keepup.app` |
| **5 — Mobile internal builds** | `eas init` + credentials; set production env vars; `preview` builds → Android internal test + iOS TestFlight internal; full device smoke (§5.2) incl. Sentry test crash, offline outbox, legal links | Testers on both platforms; zero P0 bugs |
| **6 — Production builds to store tracks** | `production` builds (validates HTTPS API URL) → `eas submit` → Play **Internal** + TestFlight **external**; fix-forward via new builds if smoke fails; complete store listings/data-safety/age rating | Builds processing in both consoles; external TestFlight approved |
| **7 — Public launch** | Play production **staged rollout 10%**, iOS **phased release**; flip landing store links live; announce (cohort: see Nova's launch pack); staff moderation queue; watch Sentry crash-free, `/ready` uptime, collector freshness daily | Public links live; dashboards green for 24 h before ramping % |

**Rollback at any step:** halt the store rollout (Play/App Store let you stop a
staged release instantly); redeploy previous API image tag + forward-fix migrations
(additive only — never edit applied migrations); restore Neon PITR or last `pg_dump`
if data is bad; ship a new mobile build (no OTA, §5.2).

---

## 8. Secrets inventory (where each lives — never in git, never `EXPO_PUBLIC_*` unless marked public)

| Secret | Lives in | Notes |
| :--- | :--- | :--- |
| `DATABASE_URL` pooled | VPS `.env.prod` | API runtime |
| `DATABASE_URL` direct | GitHub Actions secrets + release machine | Migrations + collectors (advisory lock) |
| `WRITE_SESSION_SECRET`, `AUTH_SECRET` | VPS `.env.prod` (≥32 chars each) | Rotation invalidates sessions; mobile re-requests |
| `ADMIN_API_KEY` | VPS `.env.prod` | Cache bypass (`fresh=1`); server-only |
| `R2_ACCESS_KEY_ID/SECRET` | VPS `.env.prod` | Bucket-scoped token |
| `SENTRY_DSN` | VPS `.env.prod` | Server |
| `EXPO_PUBLIC_SENTRY_DSN` | EAS production env (public) | Mobile crash reporting |
| `EXPO_PUBLIC_API_URL` | EAS production env (public) | Must be HTTPS or production build fails |
| `YOUTUBE_KEY`, `REDDIT_CLIENT_ID/SECRET`, `GIPHY_KEY`, `TENOR_KEY`… | GitHub Actions secrets | Collectors skip gracefully if unset (Reddit 403 from datacenter IPs without OAuth) |
| Google Play service-account JSON | Your machine / EAS submit secrets | `eas submit` only; never commit |
| Sentry auth token | EAS/CI secret (non-public) | Source-map upload |
| OAuth client secrets (if enabled) | VPS `.env.prod` | `GOOGLE_*_CLIENT_ID`, `APPLE_CLIENT_ID` |
| SSH keys | VPS only | Password auth disabled |

`.env` files are gitignored at root and in `apps/mobile/` — keep it that way; the
repo's `.env.example` files are the template, production values never enter them.

---

## 9. Cost summary (launch month)

| Item | Cost |
| :--- | :--- |
| Hetzner CX22 VPS | ~€4.15/mo |
| Neon Postgres free tier | $0 (upgrade ~$19/mo only when growth demands) |
| Cloudflare Pages + R2 ≤10 GB + DNS | $0 |
| GitHub Actions crons | $0 (public repo) / negligible private-repo minutes |
| Sentry free ×2, UptimeRobot free | $0 |
| Domain `keepup.app` | ~$1/mo amortized |
| Apple Developer | $99/yr · Google Play $25 once |
| **Run-rate** | **≈ €5/mo** |

---

## Appendix — command cheat sheet

```sh
# local gates (root)
npm run compile && npm run lint:check && npm test -- --runInBand && npm run test:server
npm audit --omit=dev --audit-level=high
# migrations (release step, DIRECT url)
npm run db:migrate
# collectors manual
npm run trends:collect -- --dry-run
npm run trends:backfill
npm run telemetry:rollup
# docker (repo root; prod compose adds §2.2 env)
docker build -f apps/api/Dockerfile -t keepup-api:TAG .
docker compose up --build -d            # dev-shaped; prod adds Caddy + .env.prod + R2/TRUST_PROXY
# mobile (apps/mobile)
eas build --profile preview --platform android
eas build --profile production --platform all
eas submit --platform android --latest
eas submit --platform ios --latest
# landing (landing/)
npm run build                            # → dist/ to Cloudflare Pages
```
