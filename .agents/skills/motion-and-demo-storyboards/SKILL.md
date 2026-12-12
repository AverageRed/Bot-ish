---
name: motion-and-demo-storyboards
description: >-
  Pixel's motion design, interactive HTML product demo, and 15-30s launch video
  storyboard skill inspired by heygen-com/hyperframes and frontend-design. Use
  when creating animated HTML/CSS/SVG launch teasers, interactive product tours,
  Product Hunt gallery animations, or App Store preview storyboards.
---

# Motion Design & Product Demo Storyboards

Inspired by `heygen-com/hyperframes` (HTML/CSS/GSAP timeline-as-source-of-truth) and high-craft interactive product storytelling.

## 1. Storyboard Before Animating (Max 30 Seconds)
Structure every launch teaser, demo GIF, or interactive tour around **4 crisp scenes**:
- **Scene 1 — Instant Hook (0–3s)**: Bold typography or visual tension establishing the problem (no slow fades or empty logo screens).
- **Scene 2 — Live Mechanism (3–12s)**: Cursor/tap interacting with the **real product UI** (e.g., switching Lore/Elder/Alpha, running a NameScout handle sweep, querying a Docset MCP server).
- **Scene 3 — The Payoff (12–22s)**: Crisp visual reveal of the output, speed, or insight with focused zoom/highlight on the exact element that matters.
- **Scene 4 — Clean End-Card (22–28s)**: Product name, 6-word positioning line, URL / store badge cue.

## 2. High-Craft Web Motion Rules
- Use HTML/CSS/SVG keyframes (self-contained, zero broken external CDN dependencies) with snappy spring/cubic-bezier easing (`cubic-bezier(0.22, 1, 0.36, 1)`)—never sluggish linear slides.
- Always respect `@media (prefers-reduced-motion: reduce)`.
- Keep frame pacing tight (300–500ms transitions, intentional 1.2–2.0s reading pauses so viewers actually absorb captions).
- Match exact brand colors, dark/light surfaces, and typography of the target product (`frontend-design-craft`).

## Verification
Always preview animated HTML decks/demos via `html_preview` before delivering, verifying contrast, text legibility on mobile widths, and zero horizontal overflow.
