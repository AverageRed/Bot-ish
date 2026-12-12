---
name: commit-to-content
description: >-
  Nova turns verified commits into release messaging, a changelog and product
  update drafts. Use for release briefs or launch pitches. Echo handles
  standalone build-in-public posts with social-media-playbook.
---

# Release briefs from commits

## Steps

1. **Gather real commits** (usually run by **🏃 Pip**, **⚡ Bolt**, or **📣 Nova**):
   - Find target repo(s) via `python3 scripts/dots.py project list`.
   - Inspect the last 24–72 hours of git history:
     ```bash
     git -C <workspaceRoot> log --since="72 hours ago" --stat --no-merges
     ```
   - Skip trivial `wip` / lockfile commits; spotlight user-visible features, clever technical wins, UX fixes, or speedups.

2. **Write the release brief.** Nova records the audience, previous friction, new outcome, evidence (commit, test or demo), known limits and next action in `outputs/YYYY-MM-DD/<product>-build-in-public.md` or the assigned launch brief. Distinguish merged code from a deployed feature. Add a short changelog and, if requested, a product update email.

3. **Hand off once.** Send a standalone brief to Pearl. For a founder-requested campaign with social drafts, pass the brief to Echo for platform copy. A social-only request goes directly to Echo with the commit reference. Scheduled runs end with internal notes and never initiate social work. All external material stays in draft.
