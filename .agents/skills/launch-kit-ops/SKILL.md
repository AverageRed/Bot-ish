---
name: launch-kit-ops
description: >-
  Pip's operational packaging, launch-kit assembly, directory checklist, and
  Dots studio hygiene skill. Use whenever bundling multi-bot outputs into an
  INDEX.md Founder Launch Kit, preparing startup directory packs, auditing
  Dots registries, or writing deterministic local helper scripts.
---

# Launch Kit Ops & Studio Hygiene

## 1. Multi-Bot Launch Kit Packaging
When assembling outputs under `outputs/YYYY-MM-DD/<slug>/`:
1. **Verify every file on disk** (`ls -la`, non-empty byte check) before writing `INDEX.md`. Never link a missing file.
2. **Write `INDEX.md` as a 1-Page Founder Command Center**:
   - Top-line Studio Verdict (from Vera/Orca)
   - Ordered execution phases (Phase 0 Blockers → Phase 1 Deploy/Assets → Phase 2 Beta/Launch → Phase 3 Monetization)
   - Quick table linking every specialist report (`01-*` through `06-*`) with a 1-line summary
   - Exact Founder Approvals / External Actions Checklist (every item requiring human click/paste).
3. **Hand off cleanly** to **⚪ Pearl** via `.agents/skills/handoff-to-pearl/SKILL.md` (`[delivery: final] [no-reply-needed]`).

## 2. Startup Directory & Submission Packs
When preparing launch directory lists (Product Hunt, Hacker News, BetaList, Uneed, Microlaunch, SaaSHub, AlternativeTo, There's An AI For That, etc.):
- Pre-fill exact field lengths: Name, 60-char Tagline, 260-char Short Description, Full Description, Categories, Pricing Model, Links (Home, Pricing, Privacy, Terms, Support).
- Mark all submissions **MANUAL FOUNDER SUBMIT** (never auto-submit external forms without approval).

## 3. Studio Hygiene & Script Standards
- Run `python3 scripts/dots.py validate` after any registry, profile, group, or skill change.
- Keep helper scripts zero-dependency (Python 3 stdlib), idempotent, and safe (never destructive without explicit `--force` + founder approval).
