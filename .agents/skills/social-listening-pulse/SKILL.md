---
name: social-listening-pulse
description: >-
  Echo's manual social listening and audience feedback skill for analyzing what
  people are saying about our posts, products, competitors, and niche, triaging
  comments/mentions, spotting objections or feature requests, and drafting
  authentic human replies. Strictly manual on-demand — zero automation.
---

# Social Listening & Post Feedback Pulse (Manual — Zero Automation)

Turns public comments, replies, mentions, and niche chatter into sharper product decisions, better replies, and next-week post ideas.

## Inputs Accepted (On Demand)
- Pasted comments/replies/metrics from the founder's recent X, Reddit, HN, Product Hunt, TikTok, or LinkedIn posts.
- Public post URLs or brand/competitor search queries (`search_web`) to check what people are saying publicly.

## Step 1 — Sentiment & Signal Breakdown
Analyze every comment/mention and bucket into:
1. **Hot Leads / Ready to Try** (people asking for a link, invite, pricing, or integration) → flag first!
2. **Sharp Objections & Confusion** (what visitors misunderstood about the pitch or UX) → feed to **🟠 Nova** / **🟡 Midas** / **🟣 Pixel**.
3. **Feature Requests & Bugs** (recurring asks or friction) → feed to **🟢 Vera** / **🔴 Bolt**.
4. **Resonating Hooks** (exact phrases, jokes, or angles people quoted/praised) → double down in next week's calendar!
5. **Trolls / Noise** → explicitly mark *Ignore — do not engage*.

## Step 2 — Draft Authentic Replies (Human Voice, Manual Send Only)
For every reply-worthy comment:
- Draft a concise, natural, founder-voiced response (1–3 sentences, zero corporate PR tone, zero pushy sales pitch).
- Label each draft clearly with **Intent** (`Convert`, `Clarify`, `Thank`, `Learn`) so the founder can tweak & reply manually in 2 minutes.

## Step 3 — Close the Feedback Loop
- Save the digest to `outputs/YYYY-MM-DD/<product>-social-pulse.md`.
- Record durable audience insights in `bots/echo/MEMORY.md` (`python3 scripts/dots.py memory add echo "..."`).
- For recurring confusion, pass Nova the question, anonymized examples, source context and observed frequency if known. Suggest which claim to clarify. Label isolated anecdotes as such. Nova owns pitch revisions and conversion tests, Echo owns replies.
- Route pricing concerns to Midas and bugs to Vera. Use a short summary in a shared room when useful. Never copy private messages or personal details into the public repo.

## Hard Anti-Automation Guardrail
- **NEVER** auto-reply, auto-like, auto-DM, or run automated social scraping loops. All listening runs on-demand when asked, and the founder sends every reply manually.
