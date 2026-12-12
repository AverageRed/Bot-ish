# KeepUp — Market, ICP & SEO Dossier

- **Date:** 2026-12-12
- **Bot:** 🟤 Atlas (Researcher Bot) — read-only intel. No files in `/home/kedwan/Projects/keepup` were edited.
- **Status in studio registry:** Pre-billing (`registry/projects.json` → `keepup`, Expo + Fastify + PostgreSQL/Drizzle).
- **Evidence key:** **[Verified — repo]** = read directly in the KeepUp codebase on 2026-12-12 · **[Verified — web]** = fetched from the official page on 2026-12-12 · **[Hypothesis]** = Atlas judgment to validate in launch interviews, not a measured fact.

---

## 1. What KeepUp actually is (shipped product, not the deck)

**One-liner:** A mobile trend index for memes that ranks what's rising, explains the joke in 30 seconds in three voices, and lets you trade the trend with fake money before the group chat moves on. **[Verified — repo]**

The landing page states it plainly — “GET THE LORE.” / “Find the memes taking off, figure out the joke and make your own remix before the chat moves on” — with the tagline “Follow rising memes, switch between Lore, Elder and Alpha explanations, and post your own remix” (`landing/index.html`, `landing/src/showcase/index.tsx`).

| Capability | What it is | Evidence |
|---|---|---|
| **Live trend chart** | Discover / Trends rank topics by rank + movement, with country + time-window filters, climbers, and sparkline/hype history derived from telemetry rollups | `README.md` (telemetry rollup, rankings/chart samples), `TrendsScreen.tsx`, `DiscoverScreen.tsx` |
| **30-second lore dossier** | Per meme: brief (who/what, core joke, peak), anatomy (setup → breakout → aftermath), chronology, and “use it in a sentence” | `app/i18n/en.ts` → `dossierScreen` |
| **Lore / Elder / Alpha decoders** | The same joke retold three ways: full lore, plain-words (“Elder”), slang (“Alpha”). User-selectable default decoder in Profile | `en.ts` → `profileScreen.decoder`; landing “ONE MEME. THREE TAKES.” |
| **Remix lineage** | Variants/remixes attached to a meme showing how the joke traveled; save favorites | `landing/src/showcase/index.tsx`; `feed.generated.ts` (`variants`) |
| **KUP trading game** | Buy/sell trends with KUP, portfolio + P&L, daily faucet (+10 KUP), weekly bank (+100 KUP) — **fake money, local state only** | `TrendsScreen.tsx`, `ProfileScreen.tsx`, `store/kup` (via grep); `docs/production-readiness.md` |
| **Create = submit meme *or* news** | Meme needs full lore (story + Elder + Alpha); news needs source name/link + summary. Everything lands in a **Fresh, unverified lane and never enters the ranked chart until team-verified** | `CreateScreen.tsx`, `en.ts` → `createScreen` |
| **Serious ↔ meme feed mix** | Profile slider: News-first / Balanced / Meme-first — the manual control for how much news blends into the meme feed | `en.ts` → `profileScreen.feedMix` |
| **12 categories** | animals, slang, culture, news, music, sports, gaming, movies, tech, politics, viral, media | `packages/shared/src/contracts.ts` |
| **Multilingual lore** | App strings in en/es/fr/ar/hi/bn/ja/id…; on-device lore translation is wired but **dormant pending a native rebuild** (~30 MB ML Kit model) | `app/i18n/`, `todo.md` “Reminders” |

**Launch-critical constraints (state these honestly in copy):**
- KUP trading is a **local game ledger, not server-authoritative** — “local KUP/engagement state is not an account-backed or tamper-resistant ledger” (`docs/production-readiness.md`). Never market it as real-money trading.
- Anonymous posting, no accounts, no moderation ops, and **local photo publishing needs a media-upload service** before it works publicly (same doc).
- Catalog covers are credited originals sourced largely from Reddit/MemeStand (`feed.generated.ts` credits) — provenance is a feature; keep credits visible.
- `todo.md` still says the meme→news transition is “NOT started,” but the code already ships the news kind, Fresh lane, and feed-mix slider. **Trust the code over the todo.**

---

## 2. Exact ICP

### Primary ICP — “The chronically-online friend who always gets the joke late”
- **Who:** 16–29 heavy meme consumers (students, young creators, Discord/group-chat power users) who live in r/memes, TikTok FYP, and 3–5 group chats. **[Hypothesis — validate]**
- **Acute pain:** A meme blows up in the chat, they laugh politely, and only days later learn the origin — or worse, use it wrong in front of people. The FOMO is social, not informational: *“figure out the joke … before the chat moves on”* (landing copy) names exactly this.
- **Job to be done:** “Tell me what blew up today, what it means in normal words, and give me the one sentence I can drop in chat.”
- **Why they’ll pay (later):** unlimited trends (guest limits already exist in code — `GUEST_TREND_LOCK`, 10-remix guest cap in `FeedScreen.tsx`), decoder packs, custom feed mix, lore translations. **[Verified — repo for the gates; Hypothesis for willingness to pay]**

### Secondary ICP — short-form creators who ride trends for a living
- **Who:** TikTok / Reels / Shorts creators (~10k–500k followers) posting gaming, culture, slang, sports.
- **Acute pain:** Trend half-life is days; by the time a sound/format is obvious it’s saturated. They need (a) early signal, (b) the format’s rules, (c) a remix angle. KeepUp’s rank + movement + variants map 1:1 onto that workflow.
- **Job to be done:** “Show me what’s climbing *before* it peaks, in my niche, with the format explained.”
- **Why they’ll pay:** early-mover alerts, niche/category trend feeds, exportable “use it in a sentence” hooks. **[Hypothesis]**

### Tertiary ICP — community operators (Discord mods, server owners, streamers, campus meme pages)
- **Who:** people whose status depends on being first/correct about internet culture in their community.
- **Pain:** curating a daily “what’s hot” surface for others is manual screenshot-work across Reddit/X/TikTok.
- **Job:** a single ranked swipe-file of today’s formats + one-line explanations they can paste into chat/announcements. **[Hypothesis]**

### Anti-ICP (do not target at launch)
- Meme archivists / wiki editors who want encyclopedic depth and edit wars (Know Your Meme’s crowd).
- Professional video editors who need a timeline tool (Kapwing’s crowd).
- Hard-news junkies — the news lane is unverified-until-reviewed by design; promising a news product now invites a trust failure the Fresh lane was built to prevent.

---

## 3. Competitors, pricing & the sharpest differentiation

| Competitor | What it wins on | Pricing (fetched 2026-12-12) | The gap KeepUp attacks |
|---|---|---|---|
| **Know Your Meme** | The incumbent meme encyclopedia — origin entries people Google | **Unverified in this pass:** `knowyourmeme.com` and `/pro` returned HTTP 403 on fetch (2026-12-12). Do not quote a price until re-verified. **[Verified — web attempt]** | Desktop wiki, read-only, slow to the moment: no live rank/movement chart, no three-voice decoder, no trading game, no “drop this sentence in chat” payoff |
| **Imgflip** | Meme/GIF *creation* — templates + generator; where memes get made | Free tier; **Pro Basic $5.95/mo monthly or $4.95/mo billed yearly; Pro $14.95/mo monthly or $11.95/mo billed yearly** **[Verified — web: imgflip.com/pro, /pro-basic]** | Creation ≠ discovery: Imgflip tells you nothing about what’s rising, why, or how to use it. KeepUp spots the trend; Imgflip is the downstream tool (potential embed/partner, not enemy) |
| **Kapwing** | Browser video/meme editor with AI tools; team workflows | Free (watermarked, 720p); **Pro listed at $16** and **Business at $50** on the pricing page as fetched **[Verified — web: kapwing.com/pricing; confirm billing toggle before quoting externally]** | Editor-first: no trend intel, no lore, no ranking. Proves creators already pay $16/mo for short-form tooling — KeepUp sells the *signal* upstream of the edit |
| **Reddit (r/memes, r/dankmemes, r/me_irl…)** | Where ranked memes actually surface first — KeepUp’s own catalog is credited from here **[Verified — repo]** | Free to read/post for users | No structure: origin, format rules, and peak timing are buried in comments; a screenshot dies in the scroll. KeepUp is the index *over* this chaos, with credits preserved |
| **TikTok Creative Center / trend surfaces** | Creator-facing trend discovery (sounds, hashtags, videos) | **Unverified in this pass:** the trending URL fetched 404 (2026-12-12); access/pricing not confirmed — re-check before claiming “free” | Advertiser-shaped, not meme-shaped: no origin lore, no Elder/Alpha translation, no meme-native chart across 12 categories, no mixer feed |

### The sharpest differentiation angle (recommended positioning)

> **“The Bloomberg terminal for memes — with a translator.”**

Three claims no incumbent combines:
1. **A live, ranked trend index** (rank + movement + climbers + country/window) instead of a static wiki or an editor’s template library.
2. **The 30-second decoder in three voices** (Lore / Elder / Alpha) — the joke, in plain words, and in slang, plus the exact sentence to say. This is the feature with no direct competitor in the table above.
3. **A game layer (KUP trading)** that turns “I saw it” into a daily habit — streaks, faucet, portfolio — which a wiki or editor cannot copy without changing what they are.

Proof points to lead with, all **[Verified — repo]**: landing demo (“Still awake at sunrise” in all three voices), ranked catalog with credited sources and `whyNow` context, daily-KUP streak loop.

**Honest boundary for Midas/Nova:** the moat is *signal + explanation + habit*, not creation tooling (Imgflip/Kapwing win there) and not archive depth (Know Your Meme wins there). Don’t fight on their axes.

---

## 4. Exact communities to seed (launch targets, not partnerships)

**Subreddits evidenced in KeepUp’s own catalog credits — highest intent:**
- r/memes, r/dankmemes, r/me_irl **[Verified — repo: `feed.generated.ts` source credits]**

**Adjacent subreddits to test with category-specific hooks [Hypothesis]:**
- r/explainthejoke (decoder angle — literally the job), r/starterpacks (format angle), r/TikTokCringe / r/animememes / r/ProgrammerHumor (category angles: viral, gaming, tech). Guardrail: one genuine “explained this week’s climber” dossier per sub, never blast-posting.

**X niches [Hypothesis — target the niche, not celebrities]:**
- MemeTok/meme-Twitter curators posting daily formats; “brainrot”/slang1000 accounts that explain Gen Alpha slang; gaming-clip accounts that catch formats early. Hook: screenshot the climber + Elder/Alpha pair before it peaks.

**Newsletters / cross-over audiences for the news-mix lane (later, once Fresh→verified works at volume) [Hypothesis]:**
- Readers of breezy daily-tech/news briefings (Morning Brew-style) and internet-culture coverage (Daily Dot-style) — the “serious stuff, but make it make sense” reader is KeepUp’s stated feed-mix promise **[Verified — repo: `feedMixBlurb*` strings]**.

**Directories/destination moments:** Product Hunt (decoder demo is inherently visual), App Store “what’s trending” search surfaces, and Discord servers where a daily top-5 drop becomes a ritual. **[Hypothesis]**

---

## 5. SEO keywords

### App Store (title/subtitle/keywords field)
- Head terms: `trending memes today`, `meme explainer`, `meme origin`, `meme dictionary`, `brainrot translator`, `slang translator`, `elder alpha slang`
- Long-tail (ASO keyword strings): `explain this meme`, `meme lore`, `what meme is trending now`, `meme trading game`, `find rising memes`
- **[Hypothesis]** — validate against App Store search suggestions + first-week query data; rename only with evidence.

### Web SEO (landing → programmatic pages)
The app’s data model is already a pSEO template — every meme has `{title, category, lore, elder, alpha, example, whyNow, rank, movement}` **[Verified — repo: `contracts.ts`, `feed.generated.ts`]**.

| Page pattern | Target query | Why it converts |
|---|---|---|
| `/meme/[slug]` | `[meme name] explained`, `[meme] origin`, `[meme] meaning` | Captures the exact Google queries Know Your Meme owns today — with the 30-sec brief + Elder/Alpha as the differentiator |
| `/meme/[slug]` (decoder block) | `elder vs alpha [term]`, `[slang term] meaning` | Owns the “translate brainrot for me” intent no wiki serves natively |
| `/trends/[country]/[window]` | `trending memes this week`, `top memes today [country]` | Mirrors the app’s real country/window ranking filters **[Verified — repo: `TrendsScreen`]**; fresh-page advantage, indexable daily |
| `/category/[category]` | `gaming memes trending`, `funny slang memes` | 12 categories already in the schema **[Verified — repo]** |
| Comparison/alternative pages | `Know Your Meme alternative`, `best meme explainer app`, `Imgflip alternative for trends` | Bottom-funnel, high intent; honest framing (lore+chart vs. creation) per §3 |

**Technical SEO gaps spotted [Verified — repo]:** `landing/index.html` has a title + meta description but **no Open Graph/Twitter tags** — shares of a lore demo deserve a rich card. Category/trend pages don’t exist yet on the web; the dossier content already exists in the app schema, so this is a publishing project, not a content project.

---

## 6. Positioning hooks for Nova (ready to adapt)

1. **“You don’t need to understand the meme today. You need to understand it before your group chat does.”**
2. **“One meme. Three takes. Lore, Elder, Alpha — plus the sentence to actually say.”**
3. **“Call the next meme before it peaks. Trade it with KUP, explain it like you found it.”** *(keep “fake money / game” explicit — see §1 constraints)*

## 7. Validation owed before paid push

1. Re-verify Know Your Meme Pro pricing and TikTok Creative Center access terms (both blocked in this pass — §3).
2. Interview 5 primary-ICP users + 5 creators on the “late to the joke” pain and the Elder/Alpha decoder; kill or sharpen §2 with their words.
3. Ship OG tags + `/meme/[slug]` pages for the current catalog before spending on distribution — SEO is the cheapest compounding channel this product has.

---
*Sources inspected read-only: `keepup/README.md`, `todo.md`, `docs/production-readiness.md`, `landing/{index.html,README.md,src/showcase/index.tsx}`, `apps/mobile/app.json`, `apps/mobile/app/i18n/en.ts`, `apps/mobile/app/screens/{Feed,Discover,Trends,Create,Profile}Screen.tsx` (targeted), `packages/shared/src/{contracts,content}.ts`, `packages/shared/src/feed.generated.ts` (sample). Competitor pricing fetched 2026-12-12 from imgflip.com/pro, imgflip.com/pro-basic, kapwing.com/pricing; knowyourmeme.com → 403, TikTok Creative Center trending URL → 404 (both flagged unverified above, not guessed).*
