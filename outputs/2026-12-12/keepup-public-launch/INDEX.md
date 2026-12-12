# KeepUp Public Launch — Founder Launch Roadmap

**Date:** 2026-12-12 · **Kit:** [keepup-public-launch](/home/kedwan/.t3/projects/dots/outputs/2026-12-12/keepup-public-launch) · **Verdict today:** 🔴 NO-GO for public launch/store submission until Phase 0 exits pass ([01-qa-ship-gate.md](01-qa-ship-gate.md))

**One-liner:** A mobile trend index for memes that ranks what's rising, explains the joke in 30 seconds in three voices (Lore/Elder/Alpha), and lets users remix it before the group chat moves on — “the Bloomberg terminal for memes, with a translator.” Primary ICP: 16–29 chronically-online meme consumers; secondary: short-form creators riding trends ([03-market-icp-seo.md](03-market-icp-seo.md)).

## Phase 0 — Freeze & P0 Blockers 🚫

*Owner tags: 🟢 Vera (QA) + 🔴 Bolt (release). No store spend until the tagged SHA passes.*

| # | Blocker | Exit criterion |
| :--- | :--- | :--- |
| P0-1 | Stage-1 core is uncommitted/dirty — no reproducible candidate | Commit + push as one reviewed unit, tag SHA, clean-checkout CI + EAS build green |
| P0-2 | `/privacy`, `/terms`, `/dmca`, support are dead/missing; no monitored contact | Publish all 4 on `keepup.app`, set `EXPO_PUBLIC_*_URL` in EAS prod, verify every link on a release build |
| P0-3 | Apple/Google buttons are placeholders; no native client | **Decide:** ship email-only and hide both buttons, *or* fully implement Apple+Google. Never submit placeholders |
| P0-4 | UGC publishes instantly (4-phrase filter); media URLs survive takedown; moderation is curl-only | `pending` pre-moderation (or written risk acceptance + named on-call/SLA), media GET 404s for non-published, minimal admin queue UI |
| P0-5 | No email verification / password reset — accounts unrecoverable | Single-use expiring reset flow (+ verification recommended); anti-enumeration, rate-limited |
| P0-6 | No evidenced prod deploy; docs describe the old anonymous app | Deploy exact SHA to staging behind TLS, run fresh-DB → register → post → upload → report → hide, rewrite docs/env matrix |
| P0-7 | Store privacy declarations ≠ actual collection (device ID, cohort/user telemetry, Sentry); unused Android permissions | Apple manifest + Play Data Safety written from `schema.ts`, fix “zero-PII” copy, strip `RECORD_AUDIO`/overlay/legacy storage |

Also before marketing: align guest-wall/KUP-wallet copy with shipped features (`MARKET=false`), wire or remove dead Profile Share/Rate rows, surface local-only media failures, add collector freshness alerts ([01-qa-ship-gate.md](01-qa-ship-gate.md) P1).

## Phase 1 — ~€5/mo Deploy & Store Assets ☁️

*Owner tags: 🔴 Bolt (deploy) + 🟣 Pixel (assets) + 🟠 Nova (landing copy). Run-rate ≈ €5/mo + domain ([02-deploy-and-release.md](02-deploy-and-release.md) §9).*

- **Backend:** Hetzner CX22 ~€4.15/mo, **one** API replica (process-local rate limits), Caddy TLS for `api.keepup.app` → `127.0.0.1:3000`, `TRUST_PROXY=true` only behind Caddy, explicit `CORS_ORIGIN` (the app rejects `*`).
- **Data/media:** Neon Postgres 16 free tier (direct URL for migrations/crons, pooled for API), Cloudflare R2 `keepup-media` + `media.keepup.app` **before** public signups (otherwise base64 bloats Postgres). Nightly `pg_dump` → R2 (14-day retention) + Neon PITR + **restore drill passed**.
- **Crons/observability ($0):** GitHub Actions trends-collect every 2h + telemetry-rollup every 15m, Sentry free ×2 (`keepup-api`, `keepup-mobile`), UptimeRobot on `/ready`. Editorial collector stays manual/local.
- **Landing:** Cloudflare Pages; hero rewrite — “KNOW WHY IT'S FUNNY BEFORE THE CHAT MOVES ON” + defined Lore/Elder/Alpha subhead; replace **all** dead `keepup://` CTAs with store badges/waitlist/QR; add OG/Twitter/`theme-color`/canonical (none exist today).
- **Store one-offs:** Apple Developer $99/yr + Google Play $25; confirm `com.keepup` is free on both stores *before* first build; `eas init`, credentials, Play service-account JSON never committed.
- **Pixel assets still missing:** Play 512×512 icon + Android monochrome icon (adaptive foreground exists), 6 real-build screenshots (Apple 1290×2796; Play 1440×2560 preferred), iPad screenshots **or** `supportsTablet:false`, Play feature graphic 1024×500, OG card 1200×630, unify five near-blacks to `#0B0B0F`, app name `KeepUp`, first-run gesture coach for the swipe deck ([06-design-store-assets.md](06-design-store-assets.md)).

**Phase 1 exit:** `https://api.keepup.app/ready` green from the internet, restore drill timed/passed, fresh snapshots <2h old, media serves from R2, signed preview builds smoke-tested on real devices (incl. Sentry test crash).

## Phase 2 — Closed TestFlight / Beta 🧪

*Owner tags: 🔴 Bolt + 🟢 Vera + 🟡 Midas + 🟠 Nova. Free concierge beta first — no consumer paywall Day 1 ([04-monetization-plan.md](04-monetization-plan.md)).*

1. **Builds:** EAS `preview` → Play **Internal** + TestFlight internal → external; prod builds validate HTTPS `EXPO_PUBLIC_API_URL`. No OTA — JS fixes need a new build, budget rebuild time.
2. **Funnel fix before any spend:** shareable public web meme pages with OG cards (“Still awake at sunrise — the lore”) + store CTA, replacing dead `keepup://` links; waitlist email/platform capture. This share loop is the ads budget.
3. **Cohort:** ~50 hand-picked users (Nova Week 1: fix front door → 20–50 TestFlight → top-3 fixes + public changelog). Offer: “We'll decode the 5 memes your chat can't stop sending — free, for 10 minutes of brutal feedback.”
4. **Content flywheel:** daily #1 breakout in Lore/Elder/Alpha format on TikTok/Reels/X/Reddit, always landing on a shareable web page. Seed ~30 honest trends; unverified Fresh never leads the ranked chart.
5. **Instrument Day 1:** installs, guest→signup conversion, D1/D7, quota-hits, shares-to-chat, fake-door Pro clicks/founding-list signups.

**Phase 2 exit (fix retention before chasing more users):** Midas bar — 50 users → ≥40% D7-active and ≥10 group-chat shares; Nova bar — ≥100 waitlist, ≥60% invite acceptance, ≥10 unprompted posts/remixes. Zero P0 bugs on test builds.

## Phase 3 — Public Launch & First Revenue 🚀

*Owner tags: 🟠 Nova (distribution) + 🟤 Atlas (ICP/SEO) + 🟡 Midas (revenue). Founder approves every external post/send.*

- **Rollout:** Play production **staged 10% → 50% → 100%**; iOS TestFlight external → **App Store phased release** (7-day ramp). Flip landing store links live only then; staff moderation queue; watch crash-free, `/ready`, collector freshness daily. Rollback = halt rollout, redeploy prior image tag (additive migrations only), restore PITR/dump if data is bad.
- **Distribution (Nova Week 2):** value-first Reddit (post the Lore/Elder/Alpha breakdown itself; r/memes, r/dankmemes, r/me_irl and adjacent test subs per Atlas), **Show HN** Tue–Thu US morning, then **Product Hunt** Tue–Thu. Drafts ready in [05-launch-distribution.md](05-launch-distribution.md) §4 — do not publish without founder sign-off.
- **SEO compounding (Atlas):** OG tags first, then pSEO — `/meme/[slug]` (`[meme] explained/origin/meaning`, Elder-vs-Alpha), `/trends/[country]/[window]`, `/category/[category]` (12 categories), honest alternatives pages. App Store keywords: `trending memes today`, `meme explainer`, `brainrot translator`, `explain this meme`.
- **First revenue — consumer (RevenueCat/IAP only in-app):** Free beta until **all 4 trigger parts** are true: ≥500 registered + ≥150 WAU; D7 ≥20%; ≥100 users hit a Pro limit in 7 days; ≥20 founding members pre-sold. Then Pro **$5.99/mo or $49.99/yr**, founding $2.99/mo locked (first 50), paywall only at value moments (watchlists, >7-day history, collections, translations, HD export). Re-evaluate hard at Day 60 — no trigger means escalate, don't ship a desperate paywall.
- **First revenue — B2B (paid in parallel, manually):** KeepUp Pulse Intel API founding pilot **$99/mo × 90 days** via Polar payment link + existing CLI key provisioning (3 pilots = $297 MRR). Convert to Starter $49 / Pro $149 / Enterprise $499 only when the k-anonymity floor (20 users) yields real data. Keep KUP visibly fake-money forever — never sell it.
- **Weekly scorecard (Midas → Pearl/Orca):** registered, WAU, D7%, quota-hits/day, founding-list, fake-door CTR, pilots conversations→signed, MRR by rail (RevenueCat vs Polar, never blended).

## Kit inventory

| File | Author | Use it for |
| :--- | :--- | :--- |
| [01-qa-ship-gate.md](01-qa-ship-gate.md) | 🟢 Vera | P0 blockers + pre-launch QA checklist A–H |
| [02-deploy-and-release.md](02-deploy-and-release.md) | 🔴 Bolt | ~€5/mo architecture, Day 1–7 runbook, secrets inventory |
| [03-market-icp-seo.md](03-market-icp-seo.md) | 🟤 Atlas | ICP, competitors, positioning, SEO/ASO keywords |
| [04-monetization-plan.md](04-monetization-plan.md) | 🟡 Midas | Free-beta verdict, Pro trigger, Polar B2B pilots |
| [05-launch-distribution.md](05-launch-distribution.md) | 🟠 Nova | Landing critique, hero rewrite, 2-week rollout, X/HN drafts |
| [06-design-store-assets.md](06-design-store-assets.md) | 🟣 Pixel | Landing/icon/screenshot/feature-graphic/OG specs |

## Open decisions for the founder (block Phase 0/1)

1. OAuth: **email-only (hide buttons)** vs full Apple+Google implementation?
2. Moderation: staffed `pending` queue with named on-call/SLA, or written risk acceptance?
3. iPad: capture tablet screenshots or set `supportsTablet: false`?
4. Intel/B2B API (`/api/v1/intel/*`): disable in public deploy, or accept its support/privacy surface?
5. DB choice: Neon free (Option A, GH crons reach prod) vs self-hosted Postgres on VPS (Option B, move crons to host)?

*Assembled by 🔵 Pip from the 6 specialist reports above; no files in `/home/kedwan/Projects/keepup` were edited.*
