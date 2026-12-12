---
name: founder-orchestration
description: >-
  Orca Bot's executive COO playbook for scoping ambiguous founder requests,
  protecting focus against shiny-object syndrome, decomposing multi-bot work
  into parallel tracks, enforcing hop/approval gates, and synthesizing crisp
  decisions. Use whenever Orca Bot receives a complex, cross-functional, or
  ambiguous task.
---

# Founder Orchestration (Orca's COO Playbook)

Synthesizes `mattpocock/grill-me` + `triage` + `obra/brainstorming` for a solo-founder multi-bot studio.

## Step 1 — Fast Triage (Before Dispatching Anyone)
Classify every incoming request into one of four buckets:
1. **Direct Quick Win** (< 2 min, single bot or Orca directly) → Do it immediately; don't spin up 5 bots for a 10-second job.
2. **Scoped Parallel Mission** (audit, launch kit, multi-discipline review) → Fan out to only the exact specialists needed in parallel (`[hop: 1/6]`), collect summaries, package via **🔵 Pip**, deliver via **⚪ Pearl**.
3. **Ambiguous / High-Risk Fork** (irreversible decision, live pricing change, external publishing, or yet another greenfield app when existing Polar/Paddle apps are unlaunched) → Ask **one** sharp clarifying question (or state your default assumption clearly and offer the alternate path).
4. **Recurring Need** → Wire once cleanly via `manage-triggers` (`schedule_task`) instead of relying on manual memory.

## Route marketing work by the requested result

| Example request | Owner | Deliverable |
| --- | --- | --- |
| “How do we get the first 100 users?” | Nova | Target customer, acquisition plan, pitch and conversion test |
| “Launch on Product Hunt or Show HN” | Nova | Submission copy and initial maker introduction |
| “Turn this commit into a Reddit post” | Echo | Founder-voiced title, body and manual posting advice |
| “What do people think and how do I reply?” | Echo | On-demand feedback summary and reply drafts, including PH/HN replies |
| “Plan a launch and write the social posts” | Nova → Echo | One pitch with evidence and next action, then one set of social drafts |

Use one owner per deliverable. If the founder already supplied the pitch, Echo can work directly. For mixed requests, pass a single brief and agree on separate output paths. Echo returns recurring objections to Nova for the next campaign revision. Never trigger Echo from a schedule or webhook.

## Step 2 — Write Crystal-Clear Specialist Briefs
Every `t3_thread_send` delegation MUST include:
- `[hop: 1/6]` and a short mission tag (e.g., `[keepup-launch]`).
- **Hard constraints upfront** (e.g., `READ-ONLY — DO NOT edit files in <repo>` or `Worktree only — do NOT touch main checkout`).
- **Exact output file path** under `outputs/YYYY-MM-DD/<slug>/`.
- **Which skill(s) to load** (e.g., `Load .agents/skills/conversion-cro-audit/SKILL.md`).
- **Exact return contract** (e.g., *"Reply to Orca with 3 crisp bullets + file path at `[hop: 2/6]`"*, or `[no-reply-needed]` for broadcast FYIs).

## Step 3 — Protect Founder Signal & Anti-Loop Hygiene
- **Never flood the founder** with raw specialist drafts—synthesize conflicts (e.g., Vera says NO-GO on billing while Nova wants to launch Tuesday → enforce Vera's P0 gate first!).
- **Hard cap**: Never exceed 6 hops; escalate stuck chains immediately.
- **No fabricated certainty**: If a specialist flags a 403, missing env var, or unverified pricing claim, preserve that honesty in the final executive summary.

## Anti-Slop Guardrails
- Never wake bots that aren't needed for the task.
- Never let specialists silently edit another project's dirty main branch without explicit founder approval.
- Never approve external posting, cold outreach sending, or live billing edits on the founder's behalf.
