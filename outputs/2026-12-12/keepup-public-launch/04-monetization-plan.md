# KeepUp — Monetization & Conversion Plan

**Author:** 🟡 Midas (Monetization & Sales Bot) · **Date:** 2026-12-12 · **Mode:** read-only audit of `/home/kedwan/Projects/keepup` (no files edited there)
**Audience:** 🔘 Orca Bot / founder — decision-ready, candid version

---

## 0. What I actually found (evidence, not vibes)

| Area | State |
| :--- | :--- |
| **Product** | Meme trend discovery + decoding: ranked Feed, Lore/Elder/Alpha explanation modes, remix lineage ("follow how the joke changed"), Discover search/categories, Trends charts, Create/submit, saves/likes, taste mix slider (serious↔memes). Landing pitch: "GET THE LORE." |
| **Consumer billing** | **None.** No RevenueCat, Polar, Paddle, Stripe, StoreKit/Play Billing in `apps/mobile/package.json` or anywhere in code (search hits were false positives). No entitlements, no paywall, no pricing anywhere in app or landing. |
| **Limits that exist** | Guest quota → **auth gate, not paywall**: 15 trends / 10 remixes online, 3 / 2 offline (`packages/shared/src/auth.ts:5-8`), then `requireAuth()` signup wall (`apps/mobile/app/store/auth.ts`). Registered users today get everything free, unlimited. |
| **Gamification** | Fake-money KUP trading + streaks (5 reads/day → 10 KUP, weekly 100 KUP) — but `FEATURES.MARKET = false` (`apps/mobile/app/config/features.ts`), hidden until a server-authoritative ledger exists. Good: no gambling/real-money exposure if it stays play-money and is labelled as such. |
| **B2B sleeper asset** | **KeepUp Pulse Intel API is already built** (`apps/api/src/intel.ts`): breakouts, preferences, demand-gaps, sentiment, CSV/NDJSON export; API-key tiers `starter` 60/min · `pro` 180/min · `enterprise` 600/min + export scope; k-anonymity floor of 20 unique users. Keys are provisioned by CLI only (`tools/trends/create-intel-key.ts`). **No checkout, no self-serve, no pricing page.** |
| **Landing funnel gap** | Landing (`landing/src/showcase/index.tsx`) is a showcase whose only CTAs are `keepup://` scheme links — dead ends for anyone without the app installed. No App Store/Play links, no waitlist capture, no shareable web preview per meme. The core loop is "to your group chat," but a shared meme currently can't be opened on the web. **This is the #1 conversion leak, ahead of any pricing question.** |

**Bottom line:** KeepUp today monetizes at $0 with two assets: (1) a consumer habit loop that doesn't exist yet above zero users, and (2) a B2B data API that has no buyers yet and no data worth buying until volume arrives. Anyone selling "paid Day 1" for the consumer app is selling fiction.

---

## 1. Free beta first vs paid Day 1 — verdict

### Verdict: **Free public beta first. Paid consumer turns on at a defined trigger (below). B2B Intel can be paid immediately — manually — because a B2B buyer doesn't need your consumer scale first.**

Why not paid Day 1 (consumer):
- Willingness to pay for "part of the feed is paywalled" against free TikTok/Reddit/Instagram/YouTube Shorts is ~zero at zero users. A Day-1 paywall doesn't create revenue; it creates a 0→0 funnel with extra steps and an App Store review burden (every paywall needs working purchase/restore flows).
- The guest quota already does the only job that matters now: convert curiosity into a registered user. Don't replace a working signup funnel with a purchase funnel before the product has repeat users.
- The share loop ("send this lore to the group chat") is the only free distribution KeepUp has. Paywalling lore kills the loop that makes the feed valuable to the next user.

**But "free beta" must not mean "free forever, no pricing plan":** instrument paid intent from Day 1 (fake-door Pro interest, founding-member waitlist) so the trigger below is measured, not guessed.

### Exact trigger to turn on consumer paid

Turn on KeepUp Pro **when all four are true** (review weekly; hard re-evaluation date: 60 days after public launch):

1. **Volume:** ≥ 500 registered users **and** ≥ 150 weekly active users.
2. **Habit:** D7 retention ≥ 20% on the launch cohort (if nobody comes back, a paywall just monetizes the exit).
3. **Limit pain:** ≥ 100 users hit a Pro feature limit in any rolling 7 days (limits designed in §2 — watchlists, history depth, translated languages, exports).
4. **Pre-sold demand:** ≥ 20 founding members have paid (Polar web checkout, §2) at the locked founding price. *If you can't pre-sell 20, the public price is wrong or the value isn't there — fix that before shipping IAP.*

If 60 days pass without the trigger, don't lower the bar and ship a desperate paywall — escalate to Orca with the fake-door click-through data and decide: pivot the paid surface to B2B-first, or improve retention first.

---

## 2. Pricing tiers, paywall & value-metric design

### 2a. Consumer — RevenueCat (App Store / Play IAP) is the only correct rail in-app

Digital unlocks inside a mobile app must go through Apple/Google IAP. **Do not try to route in-app purchases to Polar/Paddle to dodge the 15–30% store fee** — that's a rejection + removal risk, and $2–9 of saved commission isn't worth the account. Polar is for the B2B API (§2b) and, optionally, a pre-launch founding-member presale on the web.

**Recommended structure — 2 tiers only** (a third tier for a consumer meme app is decoration):

| | **Free (registered)** | **KeepUp Pro** |
| :--- | :--- | :--- |
| Feed / Discover / Trends | Unlimited browsing, Top charts | Unlimited, everything in Free |
| Chart history | Last **7 days** | **Full history** + velocity/burst views |
| Breakout alerts | 0 | **Up to 10 watchlist alerts** ("this meme is spiking") |
| Lore modes | Lore + Elder + Alpha (keep all 3 — it's the brand) | All 3, **+ every installed translation language** (on-device ML Kit models from `todo.md` — zero marginal cost, high perceived value) |
| Saves / collections | 1 collection, 50 saves | Unlimited collections & saves |
| Remixes | View + submit | View + submit, **HD export, no watermark** on your remix cards |
| Guest mode | Guests: existing 15 trends / 10 remixes, then signup (unchanged — it's a signup funnel, not a paywall) | — |

**Value metric:** *power-user intensity*, i.e. how deep into trends you go (history days, watchlists, collections, languages) — **never** "number of memes you may look at." Paywalling the feed itself would tax exactly the casual users whose shares grow the network.

**Price:** **$5.99/mo or $49.99/yr** (annual = anchor, ~2 months free), 7-day free trial, auto-renewing monthly by default in the paywall UI. Founding price for the pre-sale cohort: **$2.99/mo locked for life** (capped at first 50). Test $4.99 vs $7.99 once the trigger cohort exists — don't A/B a price nobody's paying yet. At App Store cut, $5.99 nets ~$4.19 (15% small-business tier) — say that plainly in the scorecard; consumer Pro is a volume business: **100 payers ≈ $419/mo net. It does not pay rent alone.**

**Paywall placement (value moments only, never session 1):**
- Creates 3rd watchlist alert → "Pro: unlimited breakout alerts"
- Taps a chart date > 7 days ago, 51st save, 2nd collection, 2nd translation language download, HD remix export.
- Never: first feed open, first lore expand, after a share. Soft paywall with a real "Not now" — a hard wall on a free meme feed will be screenshotted and mocked.

**Implementation order when trigger fires:** RevenueCat SDK (`react-native-purchases`) → entitlement `pro` → offerings Monthly/Annual → restore purchases → server-side receipts are RevenueCat's problem, keep the client dumb. ⚡ Bolt ticket, not founder work. Keep the existing guest→auth gate exactly as-is underneath.

**Explicitly not now:** ads (would torch retention for ~$1–3 RPM at this scale), selling KUP for real money (gambling-adjacent, do not), a creator tier (add only if remix-export abuse of Pro proves demand — at $9.99/mo max).

### 2b. B2B — Polar, paid from Day 1 (manually), this is where the first real money is

The Intel API tiers already in code map 1:1 onto a Polar subscription product:

| Tier | Price (test) | Entitlement (mirrors `intel.ts`) |
| :--- | :--- | :--- |
| **Starter** | $49/mo | 60 req/min, `intel:read`, 24h windows |
| **Pro** | $149/mo | 180 req/min, `intel:read`, 7-day sentiment |
| **Enterprise** | $499/mo | 600 req/min + `intel:export` (CSV/NDJSON) |

…but be candid with yourself about the catch: **k-anonymity = 20 means the API returns almost nothing until there are real users.** Nobody pays $149/mo for empty breakouts. So the Day-1 B2B motion is a **concierge founding pilot**, not self-serve checkout:

- **Founding pilot: $99/mo for 90 days**, sold by hand (Polar payment link), key provisioned via the existing CLI (zero new code), weekly "what's breaking in your niche" email from the actual data — even if thin, framed honestly as founding-partner access.
- Target buyers: meme-marketing agencies, brand social teams, trend-forecasting newsletters, indie game/streamer teams who live on meme timing. Atlas sources complainants ("I found out about this meme 3 days late") → I draft, founder approves before anything sends.
- **Realistic math:** 3 pilots at $99 = **$297 MRR**, which beats 70 consumer Pro subscribers and requires no app-store review, no paywall UI, and no 500-user trigger. Convert pilots to the table above only when k-anon data actually flows.

**Rail rule:** B2B = Polar (web, MoR handles global tax/VAT — the reason to use Polar/Paddle here at all). Consumer in-app = RevenueCat/IAP. The only crossover is the founding-member presale (§1, trigger #4), granted as a comped RevenueCat entitlement — keep it to ≤50 manual grants or it becomes a support swamp.

---

## 3. Playbook: first 50 real public users, then first 10 paying

### The funnel fix before any launch spend (do first, or every channel below leaks)
1. **Shareable web meme pages:** every meme gets a public web URL with OG image/title ("Still awake at sunrise — the lore") that renders a teaser card + "Get the lore in KeepUp" store CTA. This replaces the dead `keepup://` landing links. The group-chat share *is* the ads budget; right now it's a dead link.
2. **Store links + waitlist email capture on the landing page** (currently: scheme links only, no capture).
3. **Instrument from Day 1:** installs, signup conversion from guest quota, D1/D7 retention, quota-hit events, fake-door Pro clicks ("Pro — coming soon, join founding list"), share-sheet opens. No analytics = no trigger in §1, ever.

### First 50 users (target: 2–3 weeks, near-zero spend)
1. **Closed beta cohort (days 1–7):** TestFlight + Play closed track / hosted APK to **50 hand-picked humans**: members of meme-explaining TikTok comments, r/memes-adjacent subreddits, Discord meme servers, group-chat lore forwarders. Offer, verbatim concept: *"We'll decode the 5 memes your chat can't stop sending — free, in exchange for 10 minutes of brutal feedback."* Founder-concierge onboarding, not a store listing.
2. **Content flywheel (daily, from the product's own data):** post the day's #1 breakout meme + its Lore/Elder/Alpha take to TikTok/Reels/X/Reddit in the landing page's Lore/Elder/Alpha format. The content *is* the demo; every post ends at a shareable web meme page (fix #1 above), never at `keepup://`.
3. **Seeding supply:** backfill/rank so a new user's first session already shows climbing charts — an empty "Fresh" lane kills D1. Curate the first ~30 trends by hand if needed; a small true chart beats a large fake one (and honesty rule from `todo.md`: unverified never leads the chart).
4. **Referral mechanic:** every registered user gets a personal invite link in Profile; 5 accepted invites = 1 month Pro founding credit (only meaningful once Pro exists — announce it as founding-member credit now, it also feeds trigger #4's list).

**Success bar for "beta worked":** 50 users → ≥40% D7 active and ≥10 shares to group chats. Below that, fix retention before chasing user #51.

### First 10 paying customers (candid math first)
At a healthy 2–5% consumer conversion, **50 users yields 1–3 payers — not 10.** Anyone promising "50 users → 10 paying" is innumerate. The honest paths to 10, in order:

1. **1–3 B2B founding pilots @ $99/mo** (§2b) — counts as paying customers, pays like ~50 consumer subs, zero consumer-scale dependency. Pitch 10 named prospects via Atlas-sourced pain; I draft the outreach, founder approves each send.
2. **5–7 consumer founding members** from the beta's power cohort at $2.99/mo locked (trigger #4) — concierge DM/calls to the 20 most-active beta users personally; a personal ask to proven lovers converts at 20–30%, which is how 50 users plausibly yields ~5.
3. **Or one capped lifetime deal** ($49, first 20 only) if cash-now matters more than clean ARPU — labelled honestly as founding-member lifetime Pro. Cap it hard; uncapped lifetime deals are how you end up supporting 500 freeloaders in 2028.

**Scorecard to Pearl/Orca weekly:** registered users, WAU, D7%, quota-hits/day, founding-list signups, fake-door CTR, pilot conversations → pilots signed, MRR by rail (RevenueCat vs Polar, never blended). No fabricated numbers, ever.

### Risks I am flagging now, not later
- **Copyright/UGC:** memes are other people's media. Public launch needs the report/moderation path actually staffed (`docs/production-readiness.md` already warns anonymous posting needs abuse controls) — a DMCA mess can kill the store listing that monetization depends on.
- **KUP:** keep it visibly fake-money forever, or drop it. Real-money meme trading = gambling regulation, chargebacks, and guaranteed App Store trouble.
- **Store policy:** submit nothing with a paywall until purchase+restore flows are tested on real sandbox accounts — Vera's ship-gate, not founder's evening.
- **Don't build the news pivot to monetize:** `todo.md` Phase 2 (accounts-for-news, ranking infra) is a traction project, not a revenue project. Monetize the meme habit + Intel data that already exist.

---

### One-line assignment summary
Free beta to 50 concierge users on a fixed share funnel → instrument paid intent → turn on RevenueCat Pro ($5.99/$49.99) only at the 4-part trigger → sell Polar B2B founding pilots ($99/mo, manual) for the first real money in parallel.
