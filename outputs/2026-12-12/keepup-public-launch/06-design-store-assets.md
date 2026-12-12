# KeepUp — Design, Landing & Store Assets Critique

**Scope (read-only):** Inspected `/home/kedwan/Projects/keepup/landing/` (`index.html`, `src/showcase/index.tsx`, `src/showcase/feed.css`, `public/launch-art/`) and `/home/kedwan/Projects/keepup/apps/mobile` (`app.json`, `app.config.ts`, `assets/brand`, `assets/images`, `app/screens/{Feed,Discover,Trends,Create,Profile}Screen.tsx`, `app/navigators/FloatingTabBar.tsx`, `app/theme/{colorsDark,typography}.ts`, `app/components/OnboardingSetupSheet.tsx`). No files in `keepup` were edited.

**Verdict in one line:** The landing hero is genuinely strong and the icon/splash plumbing exists, but KeepUp has **zero store-capture assets, no OG card, a dead-end CTA funnel, and a first screen whose gestures are unteachable in a screenshot** — i.e. it looks launch-ready to a designer and store-unready to a user who has 3 seconds in a store listing.

---

## 1. Landing page — first-5-second hierarchy & conversion polish

### What works (keep, do not redesign)

- **Headline dominates correctly.** `GET THE / LORE.` in Anton at `clamp(136px, 13.3vw, 214px)` (`landing/src/showcase/index.tsx:120-124`, `feed.css:88-101`) with `LORE.` enlarged 1.3× in acid `#C5F566` on `#0B0B0F`. That is a >12:1 contrast pairing and reads in under a second at any viewport. This is the best asset in the whole launch.
- **Product-in-motion, not a static screenshot.** The right-hand phone (`Feed()`, `index.tsx:31-90`) autoplays Lore → Elder → Alpha every ~3.1s with a touch cursor on the segmented control. The core differentiation — "the same meme, three voices" — is *demonstrated*, not claimed. The lab section below (`#lore`) then lets the visitor drive the same switch themselves (`useState(voice)`, `index.tsx:163-172`), which is exactly the right hero → interactive-proof sequence.
- **One job per section.** Cover (promise) → acid banner `DISCOVER · DECODE · REMIX` → lab (proof) → `FROM THE FEED TO YOUR GROUP CHAT` three-step feature list → footer. No pricing waffle, no fake testimonial wall, no feature dump. For a pre-public app this restraint is a conversion win.
- **Craft details done right:** `prefers-reduced-motion` respected (`feed.css:384-392`), `aria-label` on the synthetic phone and `aria-pressed`/`aria-live` on the voice tabs, responsive breakpoints at 1060px/830px with the nav collapsing to logo + CTA on mobile, self-hosted fonts (`archivo.woff2` 35KB, `anton.woff2` 19KB) so no FOUT/CLS lottery, and a real `alt` on the lab figure.

### What will cost installs (fix before sending traffic)

1. **The funnel dead-ends.** Every CTA is `keepup://` deep links (`index.tsx:21, 99, 173, 209`) plus one anchor `#lore`. The README is honest that these "require KeepUp on the device" and no preview APK is distributed. A first-time visitor on desktop, or a phone without the app, clicks *Open app* and gets nothing — no App Store/Google Play badge, no QR code, no waitlist/email capture, no web fallback. **Until the store links are live this page converts curiosity into a bounce.** The hero primary CTA compounds it: "Try a translation ↓" scrolls down instead of installing — fine as secondary, wrong as the only above-fold action.
2. **No share metadata at all.** `landing/index.html` (7 lines) has title + description only: no `og:title/description/image/url`, no `twitter:card`, no `theme-color`, no canonical, no `apple-touch-icon`. Every X/WhatsApp/iMessage share of the launch link will render as a bare preview. For a meme app whose distribution *is* group chats ("TO YOUR GROUP CHAT"), this is the single most expensive missing file.
3. **The demo phone is not the real app.** The `Stage`/`Phone` kit renders a simplified recreation (lockup nav, sunrise art, segmented control, heart/comment/repeat/bookmark row). The real Feed (`FeedScreen.tsx`, ~2,800 lines) opens on a full-bleed deck with rank badge, category pill, lore teaser card with read-progress ring, engagement row and the floating tab bar. Nothing on the landing teaches that the real app is gesture-driven (see §3.1), so store screenshots cut from the landing art would actively mis-set expectations. Capture from the real build.
4. **Mobile first-5-seconds are weaker than desktop.** Below 830px the layout stacks head *then* phone (`feed.css:316-338`), so on a phone the visitor sees headline + copy + scroll CTA first and the product demo can sit below the fold — precisely on the device class that will click the store links. Consider pulling a cropped phone (or the sunrise art) into the first mobile viewport.
5. **One example carries the whole story.** Everything hangs on "Still awake at sunrise" with bespoke flat SVG art (`public/launch-art/sunrise.svg`, 2.2KB). It's charming and ownable, but it is also the *only* meme a visitor ever sees (hero, lab, and both CTAs all point at it). One broken/unfunny example = no product. Two more seeded examples in the lab rotation would de-risk taste.
6. **No trust/social-proof surface.** No launch date, no "free", no community size, no press/social links in the footer. If pricing is free-to-install, say so in the hero subcopy — store-bound users decide on price in the first screen.

---

## 2. Store asset checklist — exact specs & current state

Searched the repo (excluding `node_modules`) for screenshots, feature graphics, OG images, fastlane/metadata dirs: **none exist.** `eas.json` `submit.production` is empty `{}`. Everything below marked ❌ must be produced; ✅ is verified on disk.

### 2.1 App icon

| Asset | Spec | State |
|---|---|---|
| iOS / Play master icon | 1024×1024, PNG, **no alpha (RGB)**, no rounded-mask baked in | ✅ `apps/mobile/assets/brand/app-icon-dark.png` is 1024×1024 RGB, 6.7KB, wired in `app.json` for `icon`, `android.icon`, `ios.icon`. (Duplicate payload at `assets/images/app-icon-ios.png` — keep one source of truth.) |
| Android adaptive foreground | 1024×1024 RGBA, glyph inside center 66% safe zone (≈205–819px) | ✅ `app-icon-adaptive-foreground.png` RGBA; measured alpha bbox (299,272)–(725,752) sits inside the safe zone. `backgroundColor: #0B0B0F` in `app.json`. |
| Android monochrome (themed) icon | 1024×1024, single-color glyph for Android 13+ themed icons | ❌ Not set (`android.adaptiveIcon` has no `monochromeImage`). Add it or Android will tint-mismatch the white-on-black glyph. |
| Google Play listing icon | 512×512 PNG (32-bit w/ alpha OK) | ⚠️ Derivable: export 512×512 from `app-icon-dark.png`/`mark-dark.png` (512×512 exists in `assets/brand`). Not yet exported as a listing asset. |
| Small-size legibility | Readable at 48–60px home-screen size | ⚠️ **Risk.** The glyph is two white wedges on black (reads as "11"/quotation marks at small sizes) and occupies only ~42% of the canvas width in the adaptive foreground. Test at 60px next to competitors; consider enlarging the mark ~1.3× within the safe zone and/or shipping the acid-tinted variant so the icon is findable in a grid. White-on-black alone will disappear among dark-mode icon packs. |

### 2.2 Screenshots — 6-shot storyboard (produce from the real build, seeded content)

Capture on a clean status bar, real meme covers (not `sunrise.svg`), no guest-lock/auth-gate frames, dark theme (the app's native look). Phone frames with headline text, not raw simulator grabs.

**Apple (App Store Connect):** primary set **1290×2796** (6.9" iPhone) — also supply **1242×2688** (6.5") if that device class is targeted. Up to 10 per locale; ship 6, English first.
**⚠️ iPad obligation:** `app.json` sets `ios.supportsTablet: true`, so iPad screenshots are required for review: **2048×2732** (12.9") and/or **2064×2752** (13"). Either capture tablet layouts or set `supportsTablet: false` before submission — do not get rejected for this.

**Google Play:** phone screenshots min. 2, up to 8; use **1080×1920 minimum, 1440×2560 preferred** (16:9–2:1 range accepted). If "tablet" form factors are enabled, add 7" (1200×1920) and 10" (2560×1600) sets. Optional: a 30s+ promo video (YouTube) — the landing's Lore→Elder→Alpha autoplay *is* this video; export it.

| # | Shot (real screen) | On-image caption (≤7 words, Anton-style, acid accent) | Why it converts |
|---|---|---|---|
| 1 | Feed cover — meme art full-bleed, title + category pill + lore teaser visible | **GET THE LORE.** | Store shot 1 = thesis. Must not be the guest trends/remix lock card (which the code inserts inline — `FeedScreen.tsx:210-253`). |
| 2 | Expanded lore / TL;DR card (Elder vs Alpha) | **SAME MEME. THREE TAKES.** | The differentiator, in-app and honest. |
| 3 | Remix deck, mid-swipe with source credit chip | **SEE HOW THE JOKE TRAVELED** | Shows the swipe deck + credit etiquette competitors lack. |
| 4 | Trends list with breakout/rising pills + hype chart | **CATCH IT WHILE IT'S RISING** | "+" chart = momentum story; use a rising, not flat, series. |
| 5 | Discover (search + categories/rank) | **FIND YOUR NEXT OBSESSION** | Category breadth (gaming/slang/music…) in one frame. |
| 6 | Create / remix composer with cover preview | **ADD YOUR TAKE** | UGC promise; closes frame 1's loop (consume → explain → remix). |

### 2.3 Feature graphic (Google Play only — Apple has no equivalent)

- ❌ **Missing entirely.** Spec: **1024×500** PNG/JPEG. Composition: `#0B0B0F` field, `GET THE LORE.` lockup left-of-center, twin-peak mark + a slice of real meme art right, acid `#C5F566` accent. Keep all critical art/text inside the center ~40% safe band — Play crops to many aspect ratios in listings/ads. No tiny text, no store badges inside the graphic, no "free!" superlative claims (Play policy).

### 2.4 OG / social card (landing + launch posts)

- ❌ **Missing entirely** (no file, no meta tags — see §1.2). Spec: **1200×630** PNG/JPG (≤5MB, sRGB), plus `og:image:width/height`, `twitter:card=summary_large_image`. Recommended art: reuse the hero — dark field, `GET THE LORE.` in Anton with acid `LORE.`, sunrise art or a real meme cover cropped right, `KeepUp` lockup bottom-left. This one image will carry every X/LinkedIn/WhatsApp share of launch day.
- Also fix in `landing/index.html`: `og:url` (canonical), `theme-color: #0B0B0F`, `apple-touch-icon` 180×180 (the landing favicon is the dark SVG only; the app's web favicon is a 48×48 PNG — too small), `twitter:title/description`.

### 2.5 Splash & in-app brand (mobile)

- ✅ Splash wired: `expo-splash-screen` with `assets/brand/lockup-dark.png` (1400×396 RGBA), `imageWidth: 300`, `contain`, on `#000000` (`app.json:45-53`). Brand set is unusually complete: dark/light/tonal lockups, wordmarks, marks, app-icon variants — all present in `assets/brand/`.
- ⚠️ **Background-token drift:** splash bg `#000000` ≠ Android adaptive bg `#0B0B0F` ≠ navigator/content bg `#000000` ≠ floating tab bar `#17171C` ≠ dark theme background `#191015` (`colorsDark.ts:43`). Five near-blacks will flash against each other on cold start. Pick **`#0B0B0F` (the landing/bg token) everywhere** and let the lockup land on it once.
- ⚠️ `userInterfaceStyle: "automatic"` but the shipped look is dark-first with no verified light-mode polish pass in `theme/`; either confirm light theme screenshots or lock dark for v1.
- ⚠️ App display name in `app.json` is lowercase `keepup`; standardize to `KeepUp` for store listing consistency (store name field, not the bundle id).

---

## 3. Top 5 high-impact UI polish items before public installs

1. **Teach the deck on first run (highest leverage).** The Feed is three apps in one gesture space: vertical pager between memes, horizontal deck (swipe ← remixes, swipe → details) inside each, tap-to-toggle chrome, double-tap-to-like with heart burst, expandable lore with its own scroll-lock + read-progress ring (`FeedScreen.tsx` throughout). `OnboardingSetupSheet` only appears *after* auth and covers profile/avatar — a guest's first session gets zero gesture teaching, and the landing never mentions swiping at all. Ship a 3-step first-card coach overlay ("Swipe up · next meme / Swipe left · remixes / Double-tap · like"), a persistent swipe affordance on card 1, and a "Jump" hint (already in the top bar — surface it). Without this, first-session retention will be misdiagnosed as content churn.
2. **Fix the landing funnel end-to-end.** Store badges (App Store + Google Play) above the fold the moment listings exist, QR code for desktop→phone handoff, `keepup://` links kept only as tertiary. Add the OG/Twitter/`theme-color` meta (§2.4) today — it costs an hour and pays on every share. Add a one-line free/waitlist capture so pre-launch traffic isn't lost.
3. **Unify the brand system.** Landing runs Anton + Archivo with acid `#C5F566`; the app runs Space Grotesk (`typography.ts`) on the Ignite-derived palette (`colorsDark.ts`: peach primaries, `#191015` background) with per-category pastel badges (`typeColors`, `FeedScreen.tsx:346-375`). The acid accent — the landing's entire identity — barely exists in-app. Decide one accent token, map it into the app theme (tab active state, Create squircle, TL;DR card, breakout pills), and ship an acid-tinted icon variant for store/home-screen findability. Also rename the store-facing app name to `KeepUp`.
4. **Produce the real store capture set (§2.2–2.3).** Six phone shots + iPad set (or flip `supportsTablet`) + Play feature graphic, all from a seeded production build with real covers and a rising trend chart — captured early even if submission is weeks away, because shot 1 must clear the guest-lock frames (`GUEST_TREND_LOCK`, 10-remix lock) that the current Feed inserts inline. Reuse the landing phone animation as the Play promo video.
5. **Cold-start & asset hygiene pass.** Collapse the five near-blacks to `#0B0B0F` (splash, adaptive bg, navigator, tab bar, theme). Enlarge the adaptive glyph within its safe zone and add the Android monochrome icon. Remove/ship-gate leftover Ignite demo assets (`assets/icons/demo/*` — github/slack/podcast/clap…) currently pulled in by `assetBundlePatterns: ["assets/icons/*"]` and the `sad-face` empty-state art; they bloat the bundle and leak unfinished-template energy into a public build.

### Quick wins (under a day, do regardless)

- `landing/index.html`: OG/Twitter/theme-color/canonical/apple-touch-icon (§2.4).
- Add "Free · iOS & Android" (or launch-date/waitlist) line to hero subcopy.
- Second/third example meme in the landing lab rotation.
- Export Play listing icon (512×512) and Android monochrome icon.
- Set `name: "KeepUp"` in `app.json`; single-source the duplicated 1024 icon files.

---

*Evidence: file paths + line references inline above. Asset dimensions measured directly from the PNGs on disk (1024×1024 RGB master icon, adaptive foreground alpha bbox within safe zone, 1400×396 lockup). No screenshots, feature graphic, OG image, or fastlane metadata found anywhere in the repo outside `node_modules`.*
