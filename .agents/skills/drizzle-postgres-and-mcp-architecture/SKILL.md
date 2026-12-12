---
name: drizzle-postgres-and-mcp-architecture
description: >-
  Bolt's backend architecture skill for Drizzle ORM, PostgreSQL (Neon, pgvector,
  PGlite), zero-downtime migrations, and secure remote MCP server design. Use
  when designing schemas, auditing DB migrations/pools, or building/securing
  MCP tools across Subwins, Docset, Frameby, KeepUp, Waybo, or OpenKal.
---

# Drizzle ORM, PostgreSQL & Remote MCP Architecture

Tailored specifically to the founder's backend & AI-protocol stack (`FOUNDER.md`).

## 1. Drizzle & PostgreSQL Safety Rules
- **Migration Discipline**: Never edit an already-applied migration SQL file; always generate a new forward migration (`drizzle-kit generate`) and keep migrations idempotent/additive (expand-then-contract: add nullable column → backfill → enforce `NOT NULL` in a later deploy so live traffic never crashes mid-rollout).
- **Connection Pooling**: Separate `DATABASE_URL` (pooled, bounded `DB_POOL_MAX` for Fastify/Next runtime) from `DIRECT_DATABASE_URL` (direct non-pooled for Drizzle migrations and batch collectors).
- **Query & Index Hygiene**: Index every foreign key, tenant/user filter (`userId`, `workspaceId`), and frequent sort column (`createdAt`, `rankScore`); watch for N+1 queries inside loops and unbounded `SELECT *` without `.limit()`.
- **`pgvector` (`Docset`)**: Verify HNSW/IVFFlat index parameters match distance operator (`<=>` cosine vs `<->` L2) and scope vector queries strictly by `tenantId`/`workspaceId` BEFORE or inside the index filter to prevent cross-tenant data leaks!

## 2. Remote MCP Server Security & Craft (`Subwins`, `Docset`, `Frameby`)
- **Strict Tenant Isolation**: Authenticate every MCP request via OAuth/API key (`Better Auth` OAuth provider / API key plugin), derive `userId`/`workspaceId` strictly from the verified token—NEVER trust a `userId` passed in tool arguments!
- **Tool Design**: Give every MCP tool crisp, narrow JSON Schema inputs (`zod`), deterministic structured outputs, explicit pagination/size caps, and clear error messages without leaking stack traces or SQL errors.
- **Prompt-Injection Defense**: Clearly delimit untrusted user/external content returned by MCP resources/tools and keep destructive mutations behind explicit confirmation or scoped permissions.

## Control Lock
Never run `drizzle-kit push` or destructive migrations against a production database without explicit founder approval and a verified backup.
