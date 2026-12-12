---
name: founder-heartbeat
description: >-
  Use this skill to set up OpenClaw/Hermes-style autonomous recurring rhythms
  (daily commit-to-content, weekly revenue/portfolio scorecard, per-project
  health & PR webhooks) using T3 Code's `schedule_task` tool.
---

# Founder Heartbeat (Autonomous Studio Rhythm)

Replaces OpenClaw / Hermes Agent heartbeats & Grok Bot routines natively with T3 Code's `schedule_task`.

## Recommended Heartbeat Pack (Activate Only What the Founder Requests)

1. **Daily Commit-to-Content Pulse (Overall — Dots)**:
   - Schedule: `{ "type": "fixed_time", "timeOfDay": "19:00", "weekdays": [1, 2, 3, 4, 5] }`
   - Action: Scan last 24h commits across active projects in `registry/projects.json`, run `commit-to-content` via **📣 Nova**, and deliver 2 ready-to-post X drafts + changelog via **💍 Pearl**.

2. **Monday Solo-Founder Revenue Standup (Overall — Dots)**:
   - Schedule: `{ "type": "fixed_time", "timeOfDay": "09:30", "weekdays": [1] }`
   - Action: **🐋 Orca**, **💰 Midas**, and **🔍 Atlas** review last week's shipping momentum, update top-3 MRR priorities in `groups/revenue-war-room/chat.md`, and send a 1-page Monday Gameplan to **💍 Pearl**.

3. **Per-Project Ship-Gate / PR Webhook (Any Repo)**:
   - Schedule: `{ "type": "webhook" }` attached to target `projectId` (e.g., `Subwins`, `Docset`, `Waybo`, `NameScout`).
   - Action: On push/PR/issue events, run **🛡️ Vera**'s quick diff check & update changelog drafts, reporting anomalies to **🐋 Orca** / **💍 Pearl**.

## Execution Rules
- Always follow `.agents/skills/manage-triggers/SKILL.md` when creating, pausing, or removing schedules.
- Use `freshSession: true` on recurring tasks where context bloat isn't wanted.
- Record every active heartbeat in `registry/triggers.json`.
