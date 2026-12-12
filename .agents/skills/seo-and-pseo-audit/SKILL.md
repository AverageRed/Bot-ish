---
name: seo-and-pseo-audit
description: >-
  Atlas's technical SEO, AI-search (AEO/GEO), and programmatic SEO (pSEO)
  playbook inspired by coreyhaines31/marketingskills. Use when auditing a
  landing page or web app's organic search potential, metadata/schema gaps, or
  designing scalable pSEO page templates for solo-founder SaaS products.
---

# Technical SEO, AI-SEO & Programmatic SEO Audit

Adapted from `coreyhaines31/marketingskills` (`seo-audit`, `programmatic-seo`, `ai-seo`) for Next.js 16 / static landing solo-founder products.

## Phase 1 — Technical & Crawlability Audit (Check Real Files First)
Inspect the target repo's layout, head metadata, routes, and `public/`:
1. **Indexability**: `robots.txt`, dynamic `sitemap.xml` (`app/sitemap.ts`), canonical URLs, no accidental `noindex` on marketing routes.
2. **Metadata & Social Previews**: Unique `<title>` (50–60 chars), meta description (140–155 chars), OpenGraph (`og:title`, `og:description`, `og:image` 1200×630), Twitter card (`summary_large_image`), favicon.
3. **Structured Data (JSON-LD)**: `SoftwareApplication` / `WebApplication`, `FAQPage`, `BreadcrumbList`, and `Organization` schemas so both Google and AI search engines (Perplexity, ChatGPT Search, Google AI Overviews) parse pricing and features cleanly.
4. **Core Web Vitals / Next.js Traps**: Flag client-side-only marketing text (`"use client"` wrapping hero copy), unoptimized multi-MB hero images, missing `alt` attributes, and missing SSR on public share pages.

## Phase 2 — High-Intent Keyword & AI-SEO (GEO) Strategy
Prioritize **bottom-of-funnel, ready-to-buy** search intents over vanity high-volume terms:
- **Alternative pages**: `[Competitor] alternative`, `free [Competitor] alternative`, `open source [Category]`
- **Comparison pages**: `[Our Product] vs [Competitor]` (honest table, clear ICP callout)
- **Use-case / Integration pages**: `[Category] for [Role/Stack]` (e.g., *"MCP task manager for Claude Code"*, *"WhatsApp CRM for local clinics"*)
- **AI-Search Quotability**: Include crisp 40–60 word direct definitions, clear comparison tables, and explicit pricing/feature facts that LLMs can cite verbatim.

## Phase 3 — Programmatic SEO (pSEO) Playbook
For data-rich products (`NameScout`, `KeepUp`, `Docset`, `Subwins`), design defensible pSEO templates—NOT thin spam:
- Define the URL pattern (e.g., `/meme/[slug]`, `/check/[brand]`, `/trends/[country]/[window]`, `/templates/[use-case]`).
- Guarantee **unique data value** on every page (live metrics, schema data, real examples, internal links to related entries).
- Specify guardrails: minimum content threshold before indexing (`noindex` thin/empty pages), canonical handling, and automated sitemap inclusion.

## Anti-Slop Guardrails
- Never invent search volumes or keyword difficulty numbers—mark estimates clearly or cite verified live search results.
- Always inspect the actual codebase/HTML before claiming a tag is missing.
