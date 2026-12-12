---
name: decision-memo-and-postmortem
description: >-
  Orca and Pearl's structured 1-page Go/No-Go decision memo and blameless
  launch/incident postmortem skill inspired by mattpocock/grill-me and COO
  operating playbooks. Use when the founder faces a high-stakes strategic fork
  (which product to push, pricing shift, tech rewrite, launch timing) or after
  a major launch/incident to turn lessons into permanent studio evolutions.
---

# Decision Memos & Blameless Postmortems

Prevents overthinking on reversible decisions and prevents rushing irreversible ones.

## Mode A — 1-Page Executive Decision Memo
Use when the founder faces a tough fork (e.g., *"Launch KeepUp free vs paid?"*, *"Push Subwins or Waybo first?"*, *"Rewrite vs ship now?"*):
1. **Classify the Door**:
   - **Two-Way Door (Reversible)** → Bias to speed; recommend shipping a 48-hour test immediately.
   - **One-Way Door (Hard to Reverse — e.g., DB schema drop, public lifetime deal, App Store rejection risk)** → Slow down and verify every risk.
2. **Present Exactly 2–3 Crisp Options** (never 7 fuzzy ideas):
   - Option | Upside | Downside / Risk | Time & Cost | Reversibility.
3. **Clear COO Recommendation**: Commit to **one** recommended option with explicit *"What would make us switch?"* kill/pivot metrics.
4. Save to `outputs/YYYY-MM-DD/<slug>-decision.md` and deliver cleanly via **Pearl**.

## Mode B — Blameless Launch / Incident Postmortem
Run after any product launch, major beta milestone, or production incident:
1. **What Happened (Facts & Numbers Only)**: Exact dates, traffic/signups/conversion or downtime timeline.
2. **What Worked (Repeat This)**: Top 2–3 wins worth turning into a reusable skill.
3. **What Broke or Underperformed (Root Cause)**: Concrete root causes—never vague blame.
4. **Permanent Studio Evolution (Mandatory!)**:
   - Convert every lasting lesson into `python3 scripts/dots.py memory add <bot_id> "..."` and `python3 scripts/dots.py profile evolve <bot_id> "..."` (or upgrade the relevant `.agents/skills/<name>/SKILL.md` via `skill-architect`) so the studio never repeats the same mistake twice.
