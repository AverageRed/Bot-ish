---
name: code-to-cash
description: >-
  Use this flagship solo-founder playbook when the founder finishes coding a
  feature, release, or product and drops it into Orca Bot to run the complete
  QA -> Intel -> Monetization -> Distribution -> Design -> Growth-Code -> Packaging
  -> Pearl delivery pipeline.
---

# Code → Cash Launch & Revenue Pipeline

Use this pipeline for a full launch. For a single pitch, post or review, route only the requested work using `founder-orchestration`.

## Output Folder
`/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/<product>-launch-kit/`
- `01-qa-ship-gate.md` (**🛡️ Vera**)
- `02-market-icp-seo.md` (**🔍 Atlas**)
- `03-offer-pricing-outbound.md` (**💰 Midas**)
- `04-launch-copy-pack.md` (**🟠 Nova**, campaign and product copy)
- `04-social-drafts.md` (**🔴 Echo**, manual social drafts when in scope)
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

3. **🟠 Nova (Product growth — `[hop: 3/6]`)**:
   - Read `02-market-icp-seo.md` + `03-offer-pricing-outbound.md` + recent `git log`.
   - In `04-launch-copy-pack.md`, specify the customer, pitch, proof, caveats, acquisition channels, desired action and conversion measure. Include landing copy, Show HN submission, Product Hunt listing and maker introduction, gallery headlines and a three-email onboarding sequence.
   - Send the brief and expected file list to **Pixel** (`[hop: 4/6]`). If the founder requested social drafts, send the same brief to **Echo** in parallel at the same hop. Always omit Echo and the social file from scheduled runs.

4. **Visuals and social drafts — `[hop: 4/6]`**
   - **Pixel** builds the HTML launch deck (`05-launch-deck.html`) and OG card layout from Nova's brief.
   - **Echo** uses `social-media-playbook` to write `04-social-drafts.md`. For a full social pack, include three X threads and two Reddit drafts for relevant communities, media suggestions and local + ET posting windows. Respect a narrower request. The founder publishes manually.
   - Each contributor hands their own path and the list of expected files to **Pip** (`[hop: 5/6]`).

5. **🏃 Pip (Package & Deliver — `[hop: 5/6]`)**:
   - Wait for all in-scope files, including both `04-*` files when social drafts were requested. Verify each one, write one `INDEX.md` checklist and hand off once to **Pearl** via `handoff-to-pearl` (`[hop: 6/6]`, `[delivery: final]`).

6. **💍 Pearl (Founder Delivery)**:
   - Present the clean executive brief, clickable links to `INDEX.md` + `05-launch-deck.html`, and the exact Go/No-Go founder checklist.
