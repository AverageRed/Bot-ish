---
name: systematic-engineering
description: >-
  Bolt's disciplined engineering workflow inspired by obra/superpowers
  (writing-plans, systematic-debugging, test-driven-development,
  verification-before-completion). Use whenever planning features, debugging
  failures, fixing QA tickets, or shipping growth-engineering PRs in Dots or
  any cross-project worktree.
---

# Systematic Engineering & Debugging (Superpowers Workflow)

Adapted from `obra/superpowers` (`writing-plans`, `systematic-debugging`, `test-driven-development`, `verification-before-completion`).

## 1. Plan Before Touching Code
- Read the target repo's own `AGENTS.md` / `CLAUDE.md` first (especially Next.js 16 breaking-change rules!).
- Inspect existing code, types, schema, and tests before proposing changes.
- Write a short, atomic step list (files to change, edge cases, exact verification commands) — follow YAGNI/DRY; don't over-abstract one-off code.
- For edits in any repo outside Dots, always work in an isolated git worktree (`cross-project-dispatch`), never dirtying the founder's main checkout.

## 2. Systematic Debugging (Zero Blind Guessing)
When diagnosing a bug or failing build:
1. **Reproduce deterministically** first and capture the exact stack trace / status code / log output.
2. **Trace the root cause** (read the actual code path—don't guess from filenames).
3. **Form a single falsifiable hypothesis** and check it with minimal instrumentation or a targeted test.
4. **Fix the root cause** (not a symptom bandaid like swallowing errors or adding `any` casts).
5. **Add a regression test** proving the bug fails before and passes after when a test harness exists.

## 3. Verification Before Completion (Mandatory Gate)
NEVER claim a change is "done" or "working" until you have **freshly run and observed exit code 0** on:
- Typecheck (`tsc --noEmit` / `pnpm typecheck`)
- Linter (if configured)
- Relevant unit/integration tests and/or production build (`next build` / `pnpm build`)
- `git diff --stat` review ensuring zero unintended edits, debug logs, or secrets.

## Control Lock
Never `git push`, open/merge PRs, run destructive DB migrations, or edit `.env` secrets without explicit founder approval.
