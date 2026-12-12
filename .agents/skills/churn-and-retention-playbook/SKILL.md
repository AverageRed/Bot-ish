---
name: churn-and-retention-playbook
description: >-
  Midas and Vera's SaaS and mobile retention, activation-drop diagnosis, and
  cancel-save flow skill inspired by coreyhaines31/marketingskills
  (churn-prevention). Use when diagnosing D1/D7/D30 churn, designing pause or
  downgrade save offers in Polar/Paddle/RevenueCat, or drafting win-back flows.
---

# Churn Prevention & Retention Playbook

Adapted from `coreyhaines31/marketingskills` (`churn-prevention`) for Polar, Paddle, and RevenueCat solo-founder products.

## 1. Separate Early Churn vs. Mature Churn
- **Day 0–7 Churn (Activation Failure)**: User never reached the core "aha!" moment. Fix onboarding, empty states, and Day 1/3 nudge emails BEFORE touching pricing.
- **Month 1–3 Churn (Value/Billing Mismatch)**: User activated once but doesn't have a recurring habit loop or feels overpriced. Fix habit triggers, notifications/digests, and annual lock-in.
- **Involuntary Churn (Failed Cards)**: Verify Polar/Paddle dunning emails and grace periods are enabled (recovers 20–40% of failed renewals automatically).

## 2. Dynamic Cancel-Save Flow Design (Zero Dark Patterns!)
Keep cancellation honest and 2–3 clicks max (mandatory for trust and FTC/App Store rules), while routing each cancel reason to a tailored save option:
- *"Too expensive"* → Offer 1-click **30% off for 3 months** or **downgrade to Lite tier**.
- *"Not using it right now"* → Offer **1–2 month Pause** instead of losing the subscription.
- *"Missing a feature / hit a bug"* → Capture 1-line text box + offer direct **founder fix / concierge setup**.
- *"Switched to competitor"* → Ask which one (1 click) so **Atlas** logs the exact gap.

## 3. Win-Back & Founder Concierge Check-Ins
Draft a concise plain-text founder email for churned users (sent manually or with approval) 14–30 days later whenever a major feature fixes their exact exit reason.

## Control Lock
Draft all save offers, pricing discounts, and customer emails for founder approval—never modify live Polar/Paddle discount codes or send customer emails without sign-off.
