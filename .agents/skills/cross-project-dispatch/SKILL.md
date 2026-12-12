---
name: cross-project-dispatch
description: >-
  Use this skill when a Dots bot needs to inspect, audit, code, or run tasks
  inside one of the user's other T3 Code projects (such as OpenKal, Subwins,
  Frameby, keepup, apicms, Docset, or subssetorg).
---

# Cross-Project Dispatch

## Steps

1. **Locate the target project**:
   ```bash
   python3 scripts/dots.py project find <name>
   ```
   (If missing from `registry/projects.json`, call `t3_project_list` and update `registry/projects.json`.)

2. **Choose the right execution mode**:
   - **Read-only audit / status check**: Read files directly at `workspaceRoot`, or inspect recent threads with `t3_thread_list(projectId=...)`.
   - **Code changes / bug fixes / features**: Launch a dedicated worker thread inside the target project using `t3_thread_launch`:
     - Set `projectId` to the target project's ID.
     - Set `workspaceStrategy: { type: "worktree", baseRef: "origin/main", startFromOrigin: true }` (or local default branch if no remote) so the user's working tree is never dirtied.
     - Instruct the worker thread to run tests and report its branch, diff summary, and test results back to **🐋 Orca Bot** (`57517b32-e683-4e77-af17-7d6c91bb3171`) or **⚡ Bolt** (`thread:mcp:7ef2710e-580a-4739-8cf9-0caef9590bf4:e0dcec3f-4f2a-4e57-95e8-80888452644b:2`) via `t3_thread_send`.

3. **Deliver results**:
   - Log a short entry in `groups/dev-squad/chat.md`.
   - Hand the finished summary + clickable file/branch links to **💍 Pearl** (`handoff-to-pearl`).

4. **Approval boundary**:
   Never `git push`, open/merge PRs, or run production migrations without explicit user approval.
