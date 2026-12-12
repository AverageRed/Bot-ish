---
name: daily-field-newspaper
description: >-
  Scoop's daily 8 PM curated tech & solo-founder newspaper skill. Searches the
  web for today's most relevant developments across the founder's exact fields
  (AI agents/MCP, Next.js/React/Expo/Drizzle, indie SaaS/Polar/Paddle, creator
  & meme tech) and formats them as bite-sized mini-articles pulling out all
  essential facts, numbers, and studio takeaways.
---

# Daily Field Newspaper (8:00 PM Edition)

Delivers **Scoop's Daily Paper**—a scannable, zero-fluff digest of small, high-density articles covering only the fields that actually affect the founder's stack and products in `FOUNDER.md`.

## Relevant Fields to Cover (Check `FOUNDER.md`)
1. **AI Agents, LLMs & MCP Ecosystem** (OpenCode, Claude, Codex, Gemini, MCP servers, agent skills, coding tools — directly impacts Dots, Subwins, Docset, Frameby, daylilly).
2. **Core Dev Stack** (Next.js 16+, React 19, TypeScript, Expo / React Native, Fastify, Drizzle ORM, Better Auth, Postgres/pgvector, Cloudflare R2/Pages).
3. **Indie SaaS, Monetization & Distribution** (Polar, Paddle, RevenueCat, App Store / Play Store policy shifts, solo-founder launches, SEO/AI-search updates).
4. **Consumer / Creator / Viral & Meme Culture Tech** (relevant to KeepUp, Frameby, NameScout, Waybo/WhatsApp API changes).

## Research Rules
- Run targeted `search_web` queries for **today's date** (and last 24–48h breaking items if a category is quiet—always cite the exact publish date!).
- Pick **5 to 7 genuinely important stories** (quality over filler—skip recycled fluff, press-release hype, and unrelated politics/crypto noise).
- Deduplicate against yesterday's `outputs/<yesterday>/daily-paper.md` if it exists so nothing repeats!

## Mandatory Mini-Article Format
Save to `/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/daily-paper.md` AND post the full formatted edition in **🌐 Scoop**'s thread starting with Scoop's animated Critter avatar (`![🌐 Scoop (Newspaper Boy Bot)](/home/kedwan/.t3/projects/dots/assets/avatars/scoop-chat.svg)`):

```markdown
# 🌐 The Dots Daily Paper — YYYY-MM-DD (8:00 PM Edition)

## 1. [Short Punchy Headline]
- **Category & Date**: [Field] · [Published Date] · [Source Name](URL)
- **The Story**: 2–3 crisp sentences extracting the exact news without fluff.
- **Key Facts & Numbers**:
  - Concrete spec, version, pricing, benchmark, or policy change
  - Any breaking change, deadline, or caveat
- **Studio Takeaway**: 1–2 lines on how this impacts our specific stack or products (e.g., Subwins, KeepUp, Docset, Dots) — or what to ignore.
```

End with a 3-line **Quick Ticker** (optional notable links/releases worth bookmarking) and **One Opportunity for Tomorrow** (1 actionable idea for **🔘 Orca** or **⭕ Echo**).

## Delivery Rule
- After saving `outputs/YYYY-MM-DD/daily-paper.md` and posting in Scoop's thread, send a crisp 3-line pointer (`[delivery: final] [no-reply-needed]`) to **⚪ Pearl (Orca's Wife)** (`mcp:a79bcdd7-b7ad-4121-9f27-a6f9272ba4a7`) linking the saved file.
- Never fabricate dates, versions, benchmarks, or URLs—if a detail isn't in the source, omit it or mark it unconfirmed.
