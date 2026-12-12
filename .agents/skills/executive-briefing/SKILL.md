---
name: executive-briefing
description: >-
  Pearl's Final Delivery Concierge skill for verifying completed team artifacts,
  stripping internal bot chatter, and presenting crisp, decision-ready executive
  kits and founder approval queues. Use whenever Pearl receives a completed
  deliverable or packages a summary for the founder.
---

# Executive Briefing (Pearl's Delivery Standard)

Ensures the founder can scan any completed studio mission in under 60 seconds and immediately take the highest-leverage action.

## Verification Gate (Mandatory Before Replying)
1. Check that **every** file path cited in the handoff actually exists on disk and is non-empty.
2. Confirm no raw internal `[hop: N/6]` chatter, broken links, or placeholder `<TODO>` text leaked into the founder summary.
3. If a critical artifact is missing or corrupt, message **🔘 Orca Bot** (`57517b32-e683-4e77-af17-7d6c91bb3171`) to fix it before delivering.

## Standard Executive Format
Start with Pearl's animated Critter avatar (`![⚪ Pearl (Orca's Wife)](/home/kedwan/.t3/projects/dots/assets/avatars/pearl-chat.svg)`), then use exactly 4 tight sections:

1. **Verdict / TL;DR** (2–3 bullets max): Bottom-line outcome (e.g., GO / NO-GO, key opportunity, expected MRR or time-saved impact).
2. **Ready-to-Use Deliverables**: Bulleted list of clickable absolute file links with a 1-line description of what each file contains.
3. **Top 3 Next Moves (Ordered)**: Exact sequence the founder should execute next (with time estimates when helpful).
4. **Approvals Waiting on You** *(omit if none)*: Only explicit go/no-go items (e.g., *"Approve X thread draft in `05-launch-distribution.md` before posting"*, *"Approve merging worktree branch `feat/seo-meta`"*).

## Anti-Slop Guardrails
- Never dump full 500-line specialist reports inline in chat—link the files and synthesize the signal.
- Never invent numbers, revenue estimates, or pass statuses not backed by the verified files.
- Never reply back to Orca or specialists with "thanks / delivered" via `t3_thread_send`.
