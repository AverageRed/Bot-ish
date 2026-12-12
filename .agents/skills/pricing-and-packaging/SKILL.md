---
name: pricing-and-packaging
description: >-
  Midas's SaaS and mobile pricing architecture, value-metric design, paywall
  strategy, and first-customers revenue playbook inspired by
  coreyhaines31/marketingskills. Tailored to Polar, Paddle, and RevenueCat/IAP
  for solo founders. Use when designing pricing tiers, evaluating free-vs-paid
  launch timing, or monetizing any Dots portfolio product.
---

# Pricing, Packaging & Monetization Architecture

Adapted from `coreyhaines31/marketingskills` (`pricing-strategy`) for solo-founder web SaaS (**Polar** / **Paddle**) and mobile apps (**RevenueCat / Apple IAP / Google Play Billing**).

## Step 1 — Audit Current Billing Reality First
Inspect the target repo's `package.json`, checkout routes, webhooks, and feature limits:
- Web SaaS → **Polar** or **Paddle** (Merchant of Record handles global VAT/sales tax for a solo dev).
- iOS / Android digital features → **Apple IAP / Google Play Billing via RevenueCat** (NEVER route digital mobile features to Polar/Paddle inside native iOS/Android apps where App Store guidelines forbid it; web/B2B API plans stay on Polar/Paddle).
- Determine launch gate: If the product has zero billing and zero traction proof, specify **hard quantitative triggers** for turning on paid (e.g., WAU, D7 retention, limit-hit counts, pre-sold founding users) rather than guessing.

## Step 2 — Design Value Metric & Clean 2–3 Tier Structure
1. **Pick ONE clear value metric** that scales naturally with customer ROI (e.g., workspaces/seats, indexed docs/pages, AI generations/credits, connected numbers, API requests, tracked alerts).
2. **Keep tiers dead simple** (max 3 columns):
   - **Free / Trial** (generous enough to hit the "aha!" moment fast, capped cleanly right where power usage starts)
   - **Pro (Target Anchor)** — monthly + **annual toggle (~20–30% off)** defaulted ON, or Founding Member lock-in price for first 25–50 buyers
   - **Team / Business / API** (optional high-ticket B2B tier — often the fastest path to first $1k MRR!)
3. **Avoid solo-dev pricing traps**:
   - Underpricing B2B tools at $5/mo (requires 200 users for $1k MRR vs 20 users at $49/mo).
   - Putting core activation behind a credit card before showing value.
   - Infinite free tiers with uncapped LLM/R2/API cost exposure.

## Step 3 — Realistic First-10-Paying-Customers Math
Always ground recommendations in honest conversion math (typically 2–5% consumer free-to-paid, 10–25% warm B2B concierge pilot):
- Map exact path to first 10 paying users (founding-member cap, B2B concierge pilots, competitor-complaint outreach).
- Draft 3–5 non-spammy, value-first cold DM/email templates (marked **DRAFT — NEEDS FOUNDER APPROVAL**).

## Anti-Slop Guardrails
- Never invent MRR projections without stating explicit conversion assumptions.
- Never edit live Polar/Paddle/App Store prices or send outbound messages without founder sign-off.
