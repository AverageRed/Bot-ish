---
name: nextjs-react-expo-best-practices
description: >-
  Bolt's framework-level engineering skill inspired by vercel-labs/agent-skills
  (react-best-practices, composition-patterns) tailored to the founder's actual
  stack: Next.js 16 App Router, React 19, TypeScript, Drizzle ORM, Better Auth,
  Expo/React Native, Fastify, and Polar/Paddle billing. Use when writing,
  auditing, or optimizing code across the founder's repos.
---

# Next.js 16, React 19, Expo & Fastify Best Practices

Adapted from `vercel-labs/agent-skills` (`react-best-practices`, `composition-patterns`) for the founder's portfolio stack (`FOUNDER.md`).

## Next.js 16 & React 19 Rules
- **Check local `node_modules/next/dist/docs/`** when a repo's `AGENTS.md` flags Next.js 16 breaking changes (async `params`/`searchParams`/`cookies`/`headers`, proxy/caching changes).
- **Eliminate Request Waterfalls**: Parallelize independent server fetches (`Promise.all`), hoist static data, push `"use client"` boundaries as deep as possible so marketing/SEO pages stay Server Components.
- **Metadata & Growth Plumbing**: Use Next.js App Router `generateMetadata`, `app/sitemap.ts`, `app/robots.ts`, and `app/opengraph-image.tsx` for dynamic OG/SEO without manual HTML hacks.
- **Bundle & Render Hygiene**: Avoid heavy barrel-file imports when tree-shaking breaks, lazy-load heavy editors/3D/charts (`BlockNote`, `Three.js`), derive state instead of chaining `useEffect` syncs.

## Backend, Drizzle & Billing Patterns (Fastify / Next API)
- **Database Pools**: Separate pooled runtime connections (`DB_POOL_MAX` sized for VPS/serverless) from direct migration/CLI URLs (especially on Neon/Supabase).
- **Security & Auth (`Better Auth`)**: Enforce session/ownership checks server-side on every mutation; verify `TRUST_PROXY=true` behind Caddy/Nginx/Cloudflare so rate-limiting and secure cookies work accurately.
- **Polar / Paddle Webhooks**: Read raw body for cryptographic signature verification, make handlers idempotent on event ID, and never trust client-submitted tier flags.

## Expo / React Native & Deployment Hygiene
- Verify `app.json`/`app.config.ts`, `eas.json` (`build` + `submit` profiles + `eas.projectId`), deep-link schemes, iOS `supportsTablet`, and Android adaptive + monochrome icons before store builds.
- Keep `docker-compose.yml` env passthroughs 100% in sync with `.env.example` and runtime schema validation (`zod`/env parser).
