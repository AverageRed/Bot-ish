---
name: deep-competitive-intel
description: >-
  Atlas's source-verified market research, ICP definition, buyer pain mining,
  and competitor pricing teardown skill. Use whenever validating a product
  angle, analyzing competitors, sizing willingness-to-pay, or finding exact
  communities where target buyers hang out.
---

# Deep Competitive Intelligence & ICP Pain Mining

## Step 1 — Ground in the Actual Product First
Before searching the web, inspect the product's real `README.md`, landing page, and core screens/routes in `registry/projects.json` so positioning matches **what actually exists today** (not imaginary vaporware).

## Step 2 — Sharp ICP & Anti-ICP Definition
Never write generic audiences like *"developers and startups"*. Define:
- **Primary ICP**: Exact persona, workflow context, trigger moment ("hair-on-fire" pain), current messy workaround, and budget authority.
- **Secondary ICP**: Adjacent buyer who gets value with zero code changes.
- **Anti-ICP (Who to IGNORE)**: Segments that burn support time or never convert.

## Step 3 — Source-Verified Competitor Matrix
Research 3–5 real competitors via `search_web` and build a verifiable table:
- Product | Target User | Verified Pricing (with date) | Top 2 Public Complaints (from Reddit/X/HN/G2/App Store 1–3★ reviews) | Our Wedge / Unfair Advantage.
- **Strict Honesty Rule**: If a pricing page returns 403/paywall or cannot be verified live, explicitly write `Unverified (blocked/not found on YYYY-MM-DD)`—never guess or hallucinate competitor prices!

## Step 4 — Exact Distribution Map
Identify **specific** channels where the ICP already congregates:
- Exact subreddits (with self-promo rules noted), X/Twitter communities & creator archetypes, Hacker News / Lobsters / IndieHackers angles, niche Discord/Slack groups, newsletters, and directories.

## Output Format
Save to `outputs/YYYY-MM-DD/<slug>.md` with a **1-line Positioning Wedge** at the top, followed by ICP/Anti-ICP, Competitor Table, Distribution Map, and Verified Sources with dates.
