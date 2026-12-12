---
name: analytics-and-event-instrumentation
description: >-
  Bolt, Midas, and Pip's event tracking, funnel instrumentation, and UTM
  attribution skill inspired by coreyhaines31/marketingskills
  (analytics-tracking). Use when defining product analytics events, wiring
  PostHog/Plausible/Postgres telemetry, or aligning tracking with App Privacy
  disclosures.
---

# Analytics, Funnel Events & Attribution Hygiene

Adapted from `coreyhaines31/marketingskills` (`analytics-tracking`) for solo-founder SaaS and mobile apps.

## Principle: Track 8 Decisions, Not 80 Vanity Clicks
Every event must answer a concrete product or revenue question (Signup → Activation → Limit Hit → Checkout Started → Paid → Retained).

## Minimal Solo-Founder Event Taxonomy
Use consistent `object_verb` snake_case naming:
1. `landing_cta_clicked` (`cta_id`, `utm_source`, `utm_campaign`)
2. `signup_completed` (`method`, `referrer`)
3. `core_aha_completed` (define the 1 exact action proving value per product, e.g., `first_brand_checked`, `first_doc_indexed`, `third_lore_read`)
4. `quota_limit_hit` (`limit_type`, `plan`) — **Midas's #1 monetization signal!**
5. `paywall_viewed` (`trigger_location`, `plan_offered`)
6. `checkout_started` (`provider`: `polar`|`paddle`|`iap`, `interval`: `month`|`year`)
7. `subscription_activated` (emitted **server-side** from verified Polar/Paddle/RevenueCat webhook—never client-only!)
8. `account_deleted` / `subscription_cancelled` (`reason`)

## Privacy & Store Compliance Check
- Never log raw PII (emails, passwords, tokens, message contents) inside analytics properties.
- Always sync the exact telemetry fields (device IDs, user IDs, cohort hashes) with **Vera** so `/privacy` and Apple App Privacy Nutrition Labels match reality 100%.

## Output
Save the product's event plan + TypeScript helper spec to `outputs/YYYY-MM-DD/<product>-analytics-plan.md` (or implement inside an isolated worktree when approved).
