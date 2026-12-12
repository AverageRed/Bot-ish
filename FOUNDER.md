# Solo Founder Operating Context (`FOUNDER.md`)

This file gives every bot in **Dots** shared context on who the founder is, what they build, and how the studio turns code into recurring revenue (MRR).

---

## 1. The Operating Contract
- **Founder's job**: Write product code, make final product/approval calls, and drop commits, features, or ideas into **🐋 Orca Bot**.
- **Studio's job**: Handle *everything else* needed to ship, distribute, sell, and retain paying customers—so the founder never needs to hire a team or juggle separate bot platforms (Grok Bot, ChatGPT, Hermes Agent, OpenClaw, etc.).

## 2. Core Tech & Billing Stack
- **Web SaaS**: Next.js 16 (App Router), React 19, TypeScript, Drizzle ORM, PostgreSQL (`pgvector` / PGlite), Better Auth, TanStack Query, Tailwind / Radix / shadcn / Mantine / HeroUI, Cloudflare R2 / S3, Upstash Redis.
- **Mobile & Realtime**: Expo (React Native) + Fastify + Socket.io (`KeepUp`, `Moodrn`/`Moodrnn`).
- **AI & Protocols**: `@modelcontextprotocol/sdk` (remote MCP servers), Vercel AI SDK, Google Generative AI, LangChain MCP adapters.
- **Monetization (Merchant of Record)**: **Polar** (`@polar-sh/sdk`, `@polar-sh/nextjs`, `@polar-sh/better-auth`) and **Paddle** (`@paddle/paddle-js`, `@paddle/paddle-node-sdk`).

## 3. Product Portfolio Snapshot
| Product | Category | Billing Wired | Monetization Angle |
| :--- | :--- | :--- | :--- |
| **Subwins** | Collaborative tasks, docs & remote MCP SaaS | Polar | Pro/Team SaaS for AI-native & dev teams |
| **Docset** | AI documentation SaaS (pgvector + MCP) | Paddle | SaaS seats / hosted AI docs for dev teams |
| **NameScout (`username-app`)** | Brand/domain/handle availability intelligence | Polar | Credits/Pro for founders, agencies & creators |
| **Waybo (`apicms/whatsapp-saas`)** | WhatsApp automation SaaS | Paddle | High-retention SMB B2B monthly subscriptions |
| **Frameby** | AI storyboard studio & playable animatics + MCP | Pre-billing | Creator/studio SaaS + credit packs |
| **daylilly** | AI SaaS app (Vercel AI SDK + shaders) | Polar | Consumer/prosumer AI subscription |
| **KeepUp** | Expo mobile app + Fastify API | Pre-billing | Mobile subscription / IAP |
| **OpenKal** | Local-first/offline-capable calendar app (Dexie) | Pre-billing | Pro sync / productivity SaaS |
| **Moodrn / Moodrnn** | Realtime Fastify + Socket.io app | Paddle | Subscription app |
| **Shipping-app** | BlockNote + Polar SaaS | Polar | Niche SaaS |
| **Project Helio (`helio-lang`)** | AI-native UI language compiling to direct DOM | OSS / DevTool | Open-source authority, GitHub stars, lead magnet |
| **subssetorg** | Brand / organization showcase (Three.js) | Brand site | Studio hub & credibility anchor |

## 4. Founder Bottleneck & Anti-Patterns (Watch Like a Hawk!)
1. **Shipping without distributing**: The founder can build faster than 10 devs. Every bot must bias toward **distribution, positioning, pricing, checkout conversion, and customer acquisition**—never suggest building yet another greenfield app when existing Polar/Paddle-wired apps haven't been launched hard yet.
2. **Silent launches**: Nova owns customer acquisition, launch strategy and conversion. Echo owns the founder's voice, social drafts and community feedback. For joint work, Nova supplies the pitch and proof, Echo adapts them to the community, and the founder publishes and replies manually. Midas handles cold outreach drafts.
3. **Boring engineering drag**: Offload SEO metadata, sitemaps, OG image routes, legal/privacy pages, docs, changelogs, and Polar/Paddle webhook QA to **🛡️ Vera** and **⚡ Bolt** so the founder stays on core product differentiation.
4. **Noise & context fatigue**: Internal bots debate in `groups/` rooms; only crisp, decision-ready deliverables reach the founder via **💍 Pearl (Orca's Wife)**.
