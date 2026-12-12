---
name: commit-to-content
description: >-
  Use this skill to scan recent git commits across any of the founder's repos
  and turn real shipped engineering work into authentic Build-in-Public X posts,
  Reddit/HN snippets, changelogs, and user update emails.
---

# Commit-to-Content Engine (No Silent Shipping)

Turns the founder's daily coding into effortless daily distribution without generic AI fluff.

## Steps

1. **Gather real commits** (usually run by **🏃 Pip**, **⚡ Bolt**, or **📣 Nova**):
   - Find target repo(s) via `python3 scripts/dots.py project list`.
   - Inspect the last 24–72 hours of git history:
     ```bash
     git -C <workspaceRoot> log --since="72 hours ago" --stat --no-merges
     ```
   - Skip trivial `wip` / lockfile commits; spotlight user-visible features, clever technical wins, UX fixes, or speedups.

2. **Turn commits into channel-ready drafts** (**📣 Nova**):
   Save to `/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/<product>-build-in-public.md`:
   - **2 X/Twitter posts** (short, punchy, builder-voice, with exact suggestion of what 5-sec screen recording or screenshot to attach)
   - **1 short changelog block** (user-benefit focused, ready for `/changelog` or release notes)
   - **1 optional deep-dive hook** (if a commit solves a genuinely interesting Next.js/MCP/Drizzle/Expo problem worth a Reddit/HN post)

3. **Deliver via Pearl**:
   - Hand the finished file to **💍 Pearl** (`handoff-to-pearl`) so the founder can copy-paste in 60 seconds.
   - **Control Lock**: Never auto-publish externally without explicit founder approval.
