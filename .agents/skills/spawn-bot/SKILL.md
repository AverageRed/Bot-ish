---
name: spawn-bot
description: >-
  Use this skill when the user asks to create and onboard a brand-new bot into
  Dots with its own circular dot emoji, DiceBear Critters avatar, OpenCode Ember
  1.1 Free Max model, sidebar group, evolving profile & memory, controls,
  registry entry, and researched domain skills via `skill-architect`.
---

# Spawn & Onboard a New Bot (Full-Intelligence Standard)

Every new bot spawned into **Dots** MUST match the intelligence, skill depth, and studio standards of the core team.

## Steps

1. **Choose identity**: Pick a lowercase `id` (e.g., `sage`), memorable name, DiceBear `11.x/critters` seed, distinct background hex, and a visible, non-duplicate circular/ring dot emoji matching that background (`<dot_emoji> <Name> (<Role> Bot)`).
2. **Download animated DiceBear Critters avatar & build `48×48` chat avatar**:
   ```bash
   curl -sSL "https://api.dicebear.com/11.x/critters/svg?seed=<Seed>&animation=true&radius=22&backgroundColor=<hex>" -o /home/kedwan/.t3/projects/dots/assets/avatars/<id>.svg
   ```
   Generate `/home/kedwan/.t3/projects/dots/assets/avatars/<id>-chat.svg` with `width="48" height="48"` and `rx="20" ry="20"` on the clipPath.
3. **Equip with Elite Domain Skills (`skill-architect` — MANDATORY)**:
   - Run `.agents/skills/skill-architect/SKILL.md`!
   - Search the web for top trending open-source `SKILL.md` playbooks in this new bot's domain (`skills.sh`, `anthropics/skills`, `obra/superpowers`, `vercel-labs/agent-skills`, `coreyhaines31/marketingskills`, etc.).
   - Author 1–2 razor-sharp, anti-slop `SKILL.md` playbooks under `.agents/skills/` (or assign matching existing studio skills) so the bot launches with elite domain intelligence from Turn 1.
4. **Create brain files**:
   - Create `bots/<id>/PROFILE.md` (with `<img src="../../assets/avatars/<id>.svg" width="72" height="72">`, exact `![<title>](/home/kedwan/.t3/projects/dots/assets/avatars/<id>-chat.svg)` chat header line, mission, responsibilities, `## Owned Skills`, 3-tier `## Controls & Boundaries`, handoff rules, and `## Evolved Habits & Refinements`).
   - Create `bots/<id>/MEMORY.md` (initial founder/role context & onboarding entry).
5. **Launch the bot thread**:
   - Call `t3_thread_launch` with:
     - `title`: `"<dot_emoji> <Name> (<Role> Bot)"`
     - `modelSelection`: `{ "instanceId": "opencode", "model": "opencode/muse-ember-1.1-free", "options": { "variant": "max" } }`
   - Use `runtimeMode: "approval-required"` if the bot handles risky external actions.
6. **Assign sidebar group**:
   - Call `t3_thread_group(action: "group", threadId: <newThreadId>, group: { id: "881288e4-8f06-419f-9fd4-cd0e7d0878aa", name: "🤖 Team" })`.
7. **Update registries, rooms, docs & dashboard**:
   - Add the bot (with exact `threadId`, `link`, `modelSelection`, `avatar`, and `controls.allowedSkills`) to `registry/bots.json`.
   - Add `<id>` to `members` in `groups/team/GROUP.md` (and relevant squad rooms), `AGENTS.md`, `README.md`, and `dashboard.html`.
   - Run `python3 scripts/dots.py validate` and send the bot its onboarding brief (`[no-reply-needed]`).
