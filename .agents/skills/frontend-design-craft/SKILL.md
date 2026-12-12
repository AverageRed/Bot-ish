---
name: frontend-design-craft
description: >-
  Pixel's high-craft UI/UX, landing page, visual asset, and App Store/Play Store
  design skill inspired by anthropics/skills (frontend-design) and
  vercel-labs/agent-skills (web-design-guidelines). Use whenever designing
  landing pages, decks, OG cards, store screenshots, or critiquing app UI.
---

# Frontend Design Craft & Visual Polish

Adapted from `anthropics/skills/frontend-design` and `vercel-labs/agent-skills/web-design-guidelines`.

## Phase 1 — Commit to an Intentional Aesthetic Direction
Before writing CSS/HTML or critiquing a screen, explicitly define:
- **Design Point-of-View**: Pick a coherent tone (e.g., editorial dark precision, high-energy acid-accent consumer, warm minimalist utility, crisp Swiss dev-tool) that matches the product's brand—never generic SaaS wallpaper.
- **Color & Surface Discipline**: Unify surfaces into 2–3 intentional neutral steps + 1 crisp primary accent + semantic status tokens. Flag competing near-blacks or conflicting landing-vs-app palettes immediately.
- **Typography Hierarchy**: Pair expressive display type (for hero/headlines) with ultra-legible geometric/neo-grotesque body + monospace for data/metrics. Enforce clear scale contrast.

## Phase 2 — Anti-AI-Slop Visual Guardrails
NEVER ship or recommend:
- Generic purple-indigo gradient hero cards with floating glassmorphic blobs on Inter font.
- Wall-of-text feature grids with 6 identical icon-in-circle cards.
- Tiny illegible UI screenshots stuffed inside phone frames without bold benefit captions.
- Unexplained multi-gesture interfaces on first launch or jarring cold-start background color flashes.
- Leftover starter template assets (demo icons, default Next.js SVGs, placeholder stock avatars).

## Phase 3 — Store & Launch Asset Checklist (Web & Mobile)
When auditing or preparing a public launch, verify exact required dimensions:
- **Web / Social**: OG Card (`1200×630`), favicon set, Apple touch icon, `theme-color` meta, crisp dark/light parity.
- **App Store (iOS)**: `1024×1024` RGB no-alpha icon, 6.7"/6.9" iPhone screenshot storyboard (5–6 captioned frames showing real app UI—no locked guest gates!), iPad set if `supportsTablet: true`.
- **Google Play (Android)**: `512×512` icon, adaptive foreground + monochrome icon, `1024×500` feature graphic, 5–6 phone screenshots.

## Verification
For any HTML deck, dashboard, or mockup built in Dots, preview it with `html_preview` and inspect the screenshot before finalizing to catch clipping, contrast issues, or overflow.
