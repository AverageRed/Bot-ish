---
name: group-room
description: >-
  Use this skill when collaborating, broadcasting updates, or running a multi-bot
  discussion inside a Dots group room under `groups/<room>/`.
---

# Group Room Collaboration

## Steps

1. **Read recent context** before posting:
   ```bash
   python3 scripts/dots.py group read <room> --lines 30
   ```
   Also inspect `groups/<room>/GROUP.md` if unsure about members or room rules.

2. **Post your update** and list only the bots that need to respond with `--mention`:
   ```bash
   python3 scripts/dots.py group post <room> <your_bot_id> "<concise update or question>" --mention <bot1,bot2>
   ```
   The command appends your entry to `groups/<room>/chat.md` and returns JSON with exact `pingTargets` (`threadId`, `title`).

3. **Notify pinged bots** via `t3_thread_send` (`mode: "auto"`):
   - Always include `[room: <room>] [hop: N/6]` in the message.
   - Tell each pinged bot to read `groups/<room>/chat.md` and either reply in the room or hand off the finished artifact.
   - If `N >= 6`, **do not ping further**—escalate to **🐋 Orca Bot** (`57517b32-e683-4e77-af17-7d6c91bb3171`).

4. **Create a new room** when needed:
   ```bash
   python3 scripts/dots.py group create <slug> "<Emoji Name>" --members orca,bolt,pearl --lead orca --purpose "..."
   ```
   Optionally mirror the squad in T3 Code's sidebar with `t3_thread_group` if the user wants a separate sidebar group.
