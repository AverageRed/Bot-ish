---
slug: dev-squad
name: "🛠️ Dev & Ship Squad"
lead: orca
members: [orca, bolt, vera, atlas, pixel, pip, pearl]
max_hops: 6
---

# 🛠️ Dev & Ship Squad — QA Ship-Gate & Growth Engineering

## Purpose
Keep the founder coding core product while this squad handles pre-launch QA audits, Polar/Paddle webhook & auth checks, SEO metadata/sitemaps/OG routes, UI polish specs, docs, changelogs, and clean worktree PRs across all 14 projects.

## Typical Pipeline
1. **🛡️ Vera** audits the repo for P0/P1 launch blockers (auth, billing, SEO/meta, legal, empty states).
2. **🎨 Pixel** supplies UI/UX conversion polish specs if needed.
3. **⚡ Bolt** implements fixes & growth plumbing in an isolated git worktree (`t3_thread_launch` + `workspaceStrategy: { type: "worktree" }`) and runs tests.
4. **🏃 Pip** packages the Ship Report and **💍 Pearl** delivers the greenlight + branch summary to the founder.
