---
name: conversion-cro-audit
description: >-
  Midas's Conversion Rate Optimization (CRO) audit for landing pages, signup
  flows, onboarding activation, and paywall upgrade moments inspired by
  coreyhaines31/marketingskills. Use when diagnosing why visitors don't sign up,
  why signups don't activate, or why free users don't upgrade to paid.
---

# Conversion Rate Optimization (CRO) Audit

Adapted from `coreyhaines31/marketingskills` (`page-cro`, `signup-flow-cro`, `onboarding-cro`, `paywall-upgrade-cro`).

## Inspect the Real Funnel End-to-End
Read the actual landing page HTML/TSX, auth/signup components, onboarding screens, pricing component, and paywall triggers before writing a single recommendation.

## 5-Point Funnel Teardown

1. **Above-the-Fold 5-Second Test (Landing)**:
   - Can a cold visitor answer in 5 seconds: *What is it? Who is it for? Why is it better? What happens when I click the CTA?*
   - Flag dead-end CTAs (broken deep links, missing store badges/waitlist, unclickable demos), weak/vague headlines, and missing risk-reversal microcopy (*"Free to start · No card required"*).
2. **Trust & Proof Signals**:
   - Real product UI/demo visible above the fold? Clear pricing transparency? Privacy/Terms/support links working?
3. **Signup & First-Minute Activation**:
   - Count clicks/fields from landing click → first "aha!" moment.
   - Flag unnecessary form fields, broken OAuth buttons (`SOON` placeholders), blank empty states with no starter data/template, or unexplained UI gestures.
4. **Paywall & Upgrade Moment Placement**:
   - Are paywalls triggered at **high-intent value moments** (exporting HD, hitting history/alert limit, adding teammate) rather than random annoying popups?
   - Does the upgrade modal state exact unlocked benefits + annual savings + simple Polar/Paddle/IAP checkout?
5. **Churn & Recovery Leaks**:
   - Missing onboarding nudge, broken webhook/entitlement sync, or painful cancellation/portal flows.

## Output Format
Produce a prioritized table of **P0 Revenue Leaks (Fix Before Launch)**, **P1 Conversion Lift Wins**, and **Exact Copy/UX Diffs** referencing real file paths and line numbers so **🔴 Bolt** or **🟣 Pixel** can execute immediately.
