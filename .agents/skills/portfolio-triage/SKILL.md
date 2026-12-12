---
name: portfolio-triage
description: >-
  Use this skill to audit and rank the founder's 12+ projects in
  `registry/projects.json` by build completeness, Polar/Paddle billing readiness,
  buyer urgency, and shortest path to $1k-$10k MRR so the founder focuses on the
  highest-leverage bet.
---

# Portfolio Triage & Focus Scorecard

Prevents solo-founder shiny-object syndrome across a multi-repo portfolio.

## Steps

1. **Snapshot repo momentum & billing readiness** (**🏃 Pip** / **🛡️ Vera**):
   - Read `FOUNDER.md` and `registry/projects.json`.
   - For each active repo, inspect: last commit date (`git log -1 --format="%ci %s"`), presence of Polar/Paddle checkout + webhook routes, landing/pricing page completeness, and build/typecheck health.

2. **Score Market Demand & Speed-to-MRR** (**🔍 Atlas** + **💰 Midas** in `groups/revenue-war-room/`):
   Score each candidate (1–5) on:
   - **Shipped Readiness** (how close to accepting real money today?)
   - **Pain Urgency** (vitamin vs painkiller B2B/creator pain?)
   - **Willingness to Pay** ($19–$99+/mo recurring vs one-off?)
   - **Distribution Fit** (clear subreddits, search keywords, cold outbound targets?)
   - **Time to First $1k MRR** (fastest realistic path!)

3. **Recommend Focus Allocation** (**🐋 Orca Bot** → **💍 Pearl**):
   Save scorecard to `/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/portfolio-triage.md` with:
   - **#1 Flagship Bet (70% focus for next 30 days)**
   - **#2 Secondary Cash-Flow / Lead-Magnet Bet (20% focus)**
   - **Park / Freeze List** (products to leave untouched until #1 hits target MRR)
   - Exact next 7-day execution plan via `code-to-cash`!
   Deliver cleanly via **💍 Pearl** (`handoff-to-pearl`).
