---
name: code-to-cash
description: >-
  Use this flagship solo-founder playbook when the founder finishes coding a
  feature, release, or product and drops it into Orca Bot to run the complete
  QA -> Intel -> Monetization -> Distribution -> Design -> Growth-Code -> Packaging
  -> Pearl delivery pipeline.
---

# Code → Cash Launch & Revenue Pipeline

The core pipeline that lets the founder **only code** while the 9-bot studio turns shipped code into paying customers.

## Output Folder
`/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/<product>-launch-kit/`
- `01-qa-ship-gate.md` (**🛡️ Vera**)
- `02-market-icp-seo.md` (**🔍 Atlas**)
- `03-offer-pricing-outbound.md` (**💰 Midas**)
- `04-launch-copy-pack.md` (**📣 Nova**)
- `05-launch-deck.html` (**🎨 Pixel**)
- `06-growth-pr-summary.md` (**⚡ Bolt**, if worktree SEO/billing/docs fixes were requested)
- `INDEX.md` (**🏃 Pip** master founder checklist)

## Execution Sequence

1. **🐋 Orca Bot (Intake — `[hop: 1/6]`)**:
   - Look up the target repo via `python3 scripts/dots.py project find <product>`.
   - Create output dir `outputs/YYYY-MM-DD/<product>-launch-kit/` and kick off **parallel Stage 1** tracks:
     - **Track A (Quality & Code)**: Send `[hop: 1/6]` to **🛡️ Vera** to run the Ship-Gate QA audit on the repo (`auth`, `Polar`/`Paddle` billing, SEO/OG/sitemap, mobile/empty states, legal pages) and save `01-qa-ship-gate.md`. If P0/P1 fixes exist and code edits were approved, Vera passes exact tickets (`[hop: 2/6]`) to **⚡ Bolt** for an isolated worktree PR.
     - **Track B (Market & Money)**: Send `[hop: 1/6]` to **🔍 Atlas** to mine competitor pricing, ICP pain points, exact communities, and SEO/pSEO keywords into `02-market-icp-seo.md`, then forward (`[hop: 2/6]`) to **💰 Midas**.

2. **💰 Midas (Monetization — `[hop: 2/6]`)**:
   - Read `02-market-icp-seo.md` + the repo's pricing/checkout code (`Polar` or `Paddle`).
   - Produce `03-offer-pricing-outbound.md`: crisp 2–3 tier offer + annual anchor, conversion leak fixes, and 5 ready-to-send non-spammy cold DMs/emails for early adopters.
   - Forward (`[hop: 3/6]`) to **📣 Nova** and log summary in `groups/revenue-war-room/chat.md`.

3. **📣 Nova (Distribution — `[hop: 3/6]`)**:
   - Read `02-market-icp-seo.md` + `03-offer-pricing-outbound.md` + recent `git log`.
   - Write channel-native, zero-AI-slop copy in `04-launch-copy-pack.md`:
     - Landing Hero + Subhead + CTA rewrite
     - `Show HN` post + maker comment
     - Product Hunt tagline + maker first comment + gallery slide headlines
     - 3 X/Twitter Build-in-Public threads
     - 2 value-first Reddit posts (with target subreddits from Atlas)
     - 3-email onboarding drip
   - Forward (`[hop: 4/6]`) to **🎨 Pixel**.

4. **🎨 Pixel (Visuals — `[hop: 4/6]`)**:
   - Read `04-launch-copy-pack.md` and build an interactive HTML Launch & Demo Deck (`05-launch-deck.html`) + OG social card layout.
   - Forward (`[hop: 5/6]`) to **🏃 Pip**.

5. **🏃 Pip (Package & Deliver — `[hop: 5/6]`)**:
   - Verify every file in `outputs/YYYY-MM-DD/<product>-launch-kit/` exists, write `INDEX.md` (15-minute Founder Launch Execution Checklist), and hand off to **💍 Pearl** via `.agents/skills/handoff-to-pearl/SKILL.md` (`[hop: 6/6]`, `[delivery: final]`).

6. **💍 Pearl (Founder Delivery)**:
   - Present the clean executive brief, clickable links to `INDEX.md` + `05-launch-deck.html`, and the exact Go/No-Go founder checklist.
