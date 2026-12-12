# KeepUp — Public Launch Distribution Plan

**Owner:** 🟠 Nova (Marketer Bot) · **Date:** 2026-12-12 · **Status:** Draft only — founder approval required before any external post
**Scope:** Read-only review of `/home/kedwan/Projects/keepup` (`README.md`, `landing/`, `docs/production-readiness.md`). Nothing in KeepUp was edited.

> KeepUp in one line, from the code itself: an Expo app + Fastify/Postgres API that tracks rising memes/trends, explains each one in three voices (Lore / Elder / Alpha), shows how the joke mutated as remixes travel, and lets you post your own take. Local-first, anonymous, no account — posts are explicitly unverified.

---

## 1. Candid critique of the current `landing/` copy

### What's working
- **The phone demo is the best asset on the page.** Auto-playing Lore → Elder → Alpha on “Still awake at sunrise” (`landing/src/showcase/index.tsx:15-20, 73-77`) sells the core idea in ~3 seconds, no signup: 
  - Lore: “A sleepless stare captures the frustration of trying too hard to fall asleep.”
  - Elder: “You lie with your eyes shut all night trying to force sleep, only to open them and see daylight.”
  - Alpha: “Fake-sleeping for five hours straight just to unlock the sunrise cutscene with zero HP restored.”
- **Meta title is clear:** “KeepUp — Get the lore behind the meme” (`landing/index.html:5-6`).
- **“From the feed to your group chat”** (`index.tsx:180-182`) names the real use case.

### What's costing you conversions

1. **The CTA is a dead end for 100% of new visitors. This is the #1 problem.**
   Header/footer buttons say “Open app” / “Open KeepUp” and link to `keepup://` (`index.tsx:99-101, 209-211`) — which only works if KeepUp is already installed. `landing/README.md:5` admits it: *“App links use the mobile scheme and require KeepUp on the device. No preview APK is distributed here.”* There is no TestFlight link, no APK, no App Store link, and no email waitlist. Every launch post (X, HN, Reddit, PH) will send cold traffic to a button that does nothing. **Do not launch anywhere until this is fixed.**
2. **Hero headline is cute, not clear.** “GET THE LORE.” (`index.tsx:120-124`) assumes the reader already knows what “lore” means here. A first-time visitor has to scroll to the demo to learn it means *explanation of a meme*. The best line on the page — the Alpha caption — is buried behind an auto-playing tab swap.
3. **Subhead tries to say three things and proves none.** “Find the memes taking off, figure out the joke and make your own remix before the chat moves on” (`index.tsx:125-128`) packs discovery + explanation + remix into one breath, with no audience (“for who?”), no differentiator (the three voices), and no proof (you show one meme, not a climbing chart).
4. **Features section claims > proof shown.** “Catch a trend… See what’s climbing the charts,” “Follow the remixes… see how the joke changed,” “Add your take” (`index.tsx:184-196`) — none of those screens appear anywhere on the landing page. Only the explanation mode is demonstrated. Either show search/charts/remix lineage in the demo, or cut the claims down to what the page proves.
5. **Jargon is never defined.** Lore / Elder / Alpha are funny once seen, opaque before. Nav labels (“Lore modes,” “Features”) compound it. Define them in the subhead, once, in plain words.
6. **Missing basics a skeptical visitor needs in 5 seconds:** platform (iOS? Android? both — `apps/mobile/app.json` says both, landing says neither), price (free beta?), account requirement (none — a genuine selling point, currently hidden in `docs/production-readiness.md`, not on the page), and honesty about anonymity (posts unverified, no media hosting yet).
7. **No social proof — correctly, there is none to show yet.** Don’t invent user numbers. Use build proof instead: 25 researched lore entries in the catalog (`git log`: “Researched lore for all 25 feed entries”), live trends restored, per-minute chart samples from real collected events, never synthetic backfill (`README.md:58`). That’s credible for a beta.
8. **Release-readiness gaps that distribution will expose.** Per `docs/production-readiness.md:45-49`: signed Android/iOS builds, on-device profiling, TLS/proxy smoke test, and restore/rollback drills are still outstanding; anonymous posting has no moderation ops yet; a collector dry run skipped Reddit on 403. A public launch will surface all of this in hour one. Gate the launch on the smoke test, not on a date.

### Bottom line
Keep the demo. Fix the CTA before anything else. Rewrite the hero so a stranger knows *what it is, who it’s for, and what to do next* without scrolling.

---

## 2. Tighter hero rewrites (recommended + A/B options)

### Recommended (ship this)
- **Headline:** `KNOW WHY IT'S FUNNY BEFORE THE CHAT MOVES ON.`
- **Subhead:** KeepUp tracks memes as they climb, explains each one in three voices — **Lore** (what happened), **Elder** (the human version), **Alpha** (the group-chat version) — and lets you post the remix while it's still funny.
- **Primary CTA:** `Join the beta` → TestFlight / waitlist form *(only link TestFlight once the signed build is live; until then: “Join the waitlist”)*
- **Secondary CTA:** `See one explained ↓` (scrolls to the existing phone demo)
- **Microcopy under CTA:** Free beta · iOS + Android · No account needed

Why this works: headline names the pain (being behind in the group chat — your own “From the feed to your group chat” line, promoted), subhead defines the three voices in one sentence, CTA goes to something a stranger can actually do.

### A/B alternatives (pick one to test in week 1 X posts too)
| Option | Headline | Subhead |
|---|---|---|
| A — pain-led | `YOU'RE ALWAYS 3 DAYS BEHIND THE MEME.` | KeepUp shows what's climbing right now and explains the joke in Lore, Elder, and Alpha — so your remix lands on time. |
| B — demo-led | `ONE MEME. THREE TAKES.` (keep, but demote to section head) | Same subhead as recommended. Use “One meme. Three takes.” as the `#lore` section heading only — it already works there (`index.tsx:158-162`). |

### Supporting copy fixes (small, high-leverage)
- Nav: `Lore modes` → `See it explained` · `Features` → `How it works` · `Open app` → `Join the beta`
- Feature cards: retitle to match proof shown — 01 `See what's climbing` / 02 `Get it in three voices` / 03 `Post your remix`. Move “search across gaming, slang, music” and remix lineage claims here *only* when the demo shows them.
- Footer CTA: replace second `keepup://` with the same beta/waitlist link. One CTA, everywhere.
- Add one honest line near the footer: “Posts are anonymous and unverified for now. No account, no feed algorithm — just what's climbing.” (Matches `production-readiness.md:7`; HN/Reddit will respect it.)
- Meta description (`index.html:6`) is fine. Keep: “Follow rising memes, switch between Lore, Elder and Alpha explanations, and post your own remix in KeepUp.” — just append platforms: “…Expo app for iOS and Android. Free beta.”

---

## 3. Two-week public launch rollout

**Gate before Day 1 (no exceptions):** signed preview/TestFlight build installs on a real device, API smoke-tested behind real TLS, landing CTA points to TestFlight or waitlist (never `keepup://`), one analytics event for CTA click + one for waitlist signup. Owner: founder + 🔴 Bolt for glue; 🟢 Vera for the smoke-test checklist.

### Week 1 — Beta waitlist → X Build-in-Public
| Day | Move | Asset / exact action |
|---|---|---|
| 1–2 | **Fix the front door.** Swap all `keepup://` CTAs → beta/waitlist. Add email + platform field (iOS/Android) to waitlist. Ship hero rewrite above. | Landing diff only (not done in this mission). Record the 5-sec phone demo as a looping GIF/video for X. |
| 3 | **Closed TestFlight, 20–50 people** from waitlist + personal network. One feedback prompt: “Which meme did you first look up, and did Alpha make it funnier?” | TestFlight invite + 3-question form. Freeze features; bugs only. |
| 4–5 | **X Build-in-Public, post 1/day from real work:** (a) “researched lore for all 25 feed entries” story, (b) per-minute trend samples — history from observed activity, never synthetic backfill, (c) offline outbox that retries on launch/foreground/every 30s. Each post: 1 screenshot or the GIF, founder voice, no buzzwords. | Use Draft 1 (§4) on Day 5 as the launch thread; Days 4/6 are single-post teasers. |
| 6–7 | **Fix loop + public changelog.** Ship the top 3 beta fixes, post “you said → we fixed” on X. Open waitlist publicly in bio/link-in-post. | Changelog block: benefit-first, dates, no internal jargon. |

Week-1 success signal (decide thresholds with Orca before starting — suggested: ≥100 waitlist emails, ≥60% TestFlight invite acceptance, ≥10 people who post or remix unprompted). If activation is near zero, delay Week 2 and fix onboarding — traffic won't rescue it.

### Week 2 — Reddit/HN → Product Hunt
| Day | Move | Asset / exact action |
|---|---|---|
| 8–9 | **Reddit, value-first (not an ad drop).** One genuine post in a meme-culture community: post the “Still awake at sunrise” Lore/Elder/Alpha breakdown itself as the content, KeepUp mentioned once at the end with beta link. Read rules, no duplicate cross-posts same day. | Use Draft 2 (§4) adapted per subreddit rules; answer every comment same day. |
| 10 | **Show HN** (Tue–Thu, US morning). Draft 2 verbatim is written for HN. Stay in comments 4+ hours; be candid about anonymous/unverified posts and no media hosting yet. | HN audience will ask about ranking/collectors — the per-minute samples + shared Zod contracts story (`README.md:54-58`) is the honest technical answer. |
| 11–12 | **Bug-fix + proof week.** Ship what HN/Reddit found. Post one X follow-up with real numbers only if they exist (signups, memes looked up). Ask happy beta users for a one-line quote — use only with permission. | “Show HN follow-up” post. No invented metrics. |
| 13–14 | **Product Hunt.** Submit Tue–Thu. Tagline: “Know why it's funny before the chat moves on.” Maker comment links TestFlight/waitlist + the demo GIF. Brief 🟣 Pixel: 3 screenshots (climbing chart, three-voice explain, remix post) + OG card. | PH kit prepped Days 11–12 so launch day is posting + replying, not design. |

**Throughout:** founder approves every external post (Needs Approval tier). Nova drafts, founder publishes. Reply to every comment within hours early on — at beta scale, support *is* the marketing.

---

## 4. Ready-to-post drafts

### Draft 1 — X thread (launch day, Week 1 Day 5)
_Attach: the 5-sec Lore→Elder→Alpha phone GIF to tweet 2. Link TestFlight/waitlist only in tweet 1 and the last tweet._

> **1/** I kept being the friend who gets sent a meme 3 days late and has to pretend he gets it.
>
> So I built KeepUp: it tracks memes as they climb, then explains the joke before your group chat moves on.
>
> Free beta (iOS + Android, no account): [link]
>
> **2/** One meme, three takes. “Still awake at sunrise”:
>
> Lore: A sleepless stare captures the frustration of trying too hard to fall asleep.
> Elder: You lie with your eyes shut all night trying to force sleep, only to open them and see daylight.
> Alpha: Fake-sleeping for five hours straight just to unlock the sunrise cutscene with zero HP restored.
>
> [GIF]
>
> **3/** How it knows what's climbing: the collector + API take a chart sample every minute from real collected events. History is built from observed activity — never synthetic backfill.
>
> Stack, for the nerds: Expo + TanStack Query + Zustand offline outbox, Fastify + Postgres + Drizzle, shared Zod contracts between mobile, API, and collectors.
>
> **4/** Hardest part so far wasn't the feed. It was writing 25 lore entries that are actually funny in all three voices, and an upload queue that survives bad subway signal (retries on launch, foreground, and every 30s).
>
> **5/** Honest caveats: posts are anonymous and unverified for now, and there's no media hosting yet — publishing your own image needs that service, and the app says so instead of erroring.
>
> **6/** Beta is open. Join on TestFlight / the waitlist here: [link]
>
> Tell me the first meme you'd look up. I'll explain it in Alpha in the replies.

### Draft 2 — Show HN / Reddit post (Week 2, Days 8–10)
_Title for HN:_ `Show HN: KeepUp – memes explained in Lore, Elder, and Alpha before the group chat moves on`
_Reddit adaptation:_ same body, title = the meme breakdown itself; post only where self-promo rules allow, lead with the content not the product.

> Hi HN — I built KeepUp because I was tired of being sent memes I didn't get, days after they peaked.
>
> KeepUp tracks rising memes/trends (per-minute chart samples from collected events — history is observed activity, never synthetic backfill), and for each one gives three explanations of the joke:
>
> - **Lore** — what actually happened
> - **Elder** — the plain human version
> - **Alpha** — the group-chat version (“Fake-sleeping for five hours straight just to unlock the sunrise cutscene with zero HP restored.”)
>
> You can also follow how a meme mutated through remixes and post your own take.
>
> Demo (no install needed): [landing link]
> Beta: [TestFlight / waitlist link] — iOS + Android, no account.
>
> Built solo: Expo/React Native mobile (TanStack Query, Zustand with a durable offline outbox, MMKV/SQLite fallback), Fastify + PostgreSQL + Drizzle API, shared Zod contracts across mobile/API/collectors. Trend rollups run every minute locally; production uses a scheduled worker.
>
> Honest limitations I'd rather you hear from me: posts are anonymous and unverified (write access uses a short-lived server-signed capability — it proves issuance, not identity), there's no media hosting yet, and moderation tooling is minimal. I'd genuinely like feedback on (1) whether the three-voice format is actually useful or just a gimmick, and (2) what you'd want from trend ranking before trusting it.
>
> Thanks for looking — I'll be in the comments.

---

## 5. Pre-launch checklist for Orca / Vera / Pixel (not Nova's to ship)
- [ ] Signed TestFlight + Android preview builds install on real devices; API smoke-tested behind TLS (`production-readiness.md:49`)
- [ ] Landing: all `keepup://` CTAs → beta/waitlist; hero per §2; CTA-click + signup events firing
- [ ] Abuse/moderation minimum: rate limits already in place (writes 10/min/IP); decide who watches `/ready`, collector freshness, and crash-free sessions during launch week
- [ ] Pixel: 5-sec demo GIF, 3 PH screenshots, OG card — from the *actual* app, not mockups
- [ ] Founder approves Draft 1 + Draft 2 verbatim before any publish (draft-only boundary)

*No external post in this plan is published or scheduled by Nova. Copy above is ready for founder review.*
