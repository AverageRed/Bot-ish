---
name: handoff-to-pearl
description: >-
  Use this skill when a user-facing task is complete and ready to be delivered to
  the user via Pearl (Orca's Wife), the Final Delivery Concierge.
---

# Final Delivery Handoff to 💍 Pearl

## When to Use
Any time the user asked **🐋 Orca Bot** for work that produces a final answer, report, copy, code summary, or visual deliverable.

## Steps

1. **Verify deliverables on disk**:
   Confirm every output file path exists (preferably under `/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/` or in the target project repo).

2. **Send a structured handoff** to **💍 Pearl (Orca's Wife)** (`mcp:a79bcdd7-b7ad-4121-9f27-a6f9272ba4a7`) via `t3_thread_send`:
   Include:
   - **Task title**: What the user asked for
   - **Summary**: 2–4 crisp bullets of the finished result
   - **Artifacts**: Exact absolute file paths
   - **Contributors**: Which bots worked on it
   - **Open decisions / approvals** (if any): Only flag if user action is needed
   - Tag: `[delivery: final] [no-reply-needed]`

3. **Pearl's Presentation Rules** (when Pearl receives `[delivery: final]`):
   - Verify the cited files exist.
   - Present a clean, warm, concise response directly to the user with clickable file links.
   - Do **not** call `t3_thread_send` back to Orca or specialists unless something is missing or broken.
