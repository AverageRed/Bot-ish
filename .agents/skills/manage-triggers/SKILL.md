---
name: manage-triggers
description: >-
  Use this skill when setting up, listing, pausing, testing, or deleting overall
  (Dots) or per-project routines, cron-like schedules, or event-driven webhooks
  using T3 Code's `schedule_task` tools.
---

# Manage Overall & Per-Project Triggers

Dots supports both **Overall (HQ)** triggers and **Per-Project** triggers using T3 Code's native `schedule_task`, `list_scheduled_tasks`, `run_scheduled_task_now`, and `delete_scheduled_task`.

## Trigger Types
- `fixed_time`: `{ "type": "fixed_time", "timeOfDay": "09:00", "weekdays": [1,2,3,4,5] }`
- `interval`: `{ "type": "interval", "everyMs": 3600000 }` (min 60000ms)
- `once`: `{ "type": "once", "runAt": "2026-12-15T09:00:00Z" }`
- `webhook`: `{ "type": "webhook", "signature": {...}, "filters": [...], "dedupe": {...} }`

## Overall vs. Per-Project Setup

1. **Overall Trigger (runs in Dots)**:
   - Call `schedule_task` without `projectId` (defaults to Dots `f11da06a-af98-4f21-87b3-2df5d91736e1`).
   - Set `bindToCurrentThread: true` to wake **🐋 Orca Bot** (or `freshSession: true` for clean recurring runs without context bloat).
   - End the prompt with: *"Deliver the final summary to 💍 Pearl (`mcp:a79bcdd7-b7ad-4121-9f27-a6f9272ba4a7`) via `t3_thread_send`."*

2. **Per-Project Trigger (runs inside another repo)**:
   - Look up `projectId` with `python3 scripts/dots.py project find <name>`.
   - Call `schedule_task` with that `projectId` and `bindToCurrentThread: false` (so it runs inside the target repo).
   - End the prompt with: *"Send your concise report via `t3_thread_send` to 🐋 Orca Bot (`57517b32-e683-4e77-af17-7d6c91bb3171`) or 💍 Pearl (`mcp:a79bcdd7-b7ad-4121-9f27-a6f9272ba4a7`)."*

3. **Track in Registry**:
   - Record the returned `scheduledTaskId`, scope, schedule, and purpose in `registry/triggers.json` (and add its ID to the project's `triggers` array in `registry/projects.json` if per-project).
   - **Webhook note**: Creation returns `webhookUrl` once—report it directly to the user; never commit webhook secrets to git (use `request_secret` -> `signature.secretRef`).

4. **Pause / Run / Delete**:
   - Pause: `schedule_task(scheduledTaskId=..., enabled=false)`
   - Manual test: `run_scheduled_task_now(taskId=...)`
   - Delete: `delete_scheduled_task(scheduledTaskId=...)` and remove from `registry/triggers.json`.
