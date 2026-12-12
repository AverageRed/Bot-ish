---
name: skill-architect
description: >-
  Orca Bot's meta-skill for discovering trending open-source agent skills on the
  web, authoring high-craft SKILL.md playbooks using progressive disclosure and
  anti-slop standards, upgrading existing bot skills, and equipping any newly
  spawned bot with elite domain intelligence. Use whenever creating a new skill,
  upgrading a bot's capabilities, or spawning a new bot.
---

# Skill Architect (Orca's Meta-Skill Creator)

Grounded in Anthropic's `skill-creator` standard, `vercel-labs/find-skills`, and `mattpocock/writing-for-agents`. Every new or existing bot in **Dots** reaches studio-grade intelligence through this loop.

## When to Invoke
- Whenever `spawn-bot` creates a brand-new bot (mandatory step so every new bot matches the studio's intelligence).
- Whenever a bot underperforms, outputs generic "AI slop", or enters a new domain.
- Whenever the founder asks to research and install better/trending skills.

## Phase 1 — Research Trending Benchmarks First
1. Search the web (`search_web`) for the highest-signal community `SKILL.md` playbooks in the target domain (`skills.sh`, `anthropics/skills`, `obra/superpowers`, `vercel-labs/agent-skills`, `coreyhaines31/marketingskills`, `mattpocock/skills`, etc.).
2. Extract **concrete decision frameworks, checklists, failure modes, and anti-slop directives**—never copy bloated boilerplate verbatim.
3. Adapt every rule to our actual solo-founder context in `FOUNDER.md` (Next.js 16, React 19, Expo, Drizzle, Better Auth, Polar/Paddle/RevenueCat, MCP, T3 Code).

## Phase 2 — Author Using Progressive Disclosure (3 Tiers)
Create `.agents/skills/<skill-name>/SKILL.md`:
- **Level 1 (YAML Frontmatter — always loaded, keep crisp)**:
  - `name`: lowercase hyphenated, max 64 chars, matches directory name.
  - `description`: third-person, under 400 chars, explicitly states **what** the skill does AND **when** to trigger it (include exact keywords/scenarios so discovery never misses).
- **Level 2 (`SKILL.md` Body — loaded on demand, < 250 lines ideal / < 500 hard cap)**:
  - **Core Framework / Decision Gate**: exact method before acting.
  - **Step-by-Step Procedure**: concrete, verifiable actions with exact output paths or formats.
  - **Anti-Slop & Hard Guardrails**: explicitly list what NOT to do (e.g., banned clichés, unverified claims, skipped tests, unauthorized external actions).
  - **Verification / Done Criteria**: how the bot proves the output is complete.
- **Level 3 (Optional `references/` or `scripts/`)**:
  - Push bulky checklists, templates, or deterministic scripts into `references/` or `scripts/` and link conditionally so the main body stays lean.

## Phase 3 — Wire Into the Studio & Validate
1. Assign `<skill-name>` to the owning bot(s) in `registry/bots.json` (`controls.allowedSkills`) and their `bots/<id>/PROFILE.md` (`## Owned Skills`).
2. Run `python3 scripts/dots.py validate` — fix any frontmatter or JSON error immediately.
3. Notify the upgraded bot(s) (`[no-reply-needed]`) so they know their new skill exists and when to activate it.

## Phase 4 — Eval & Continuous Refinement Loop
- After the first real task using the skill, review the output:
  - Did the bot trigger the skill cleanly? If not, sharpen the YAML `description` triggers.
  - Did it still hit an edge case or produce fluff? Add an explicit rule under `Anti-Slop & Guardrails` and log a profile evolution via `python3 scripts/dots.py profile evolve <bot_id> "<lesson>"`.
