---
name: manage-connectors
description: >-
  Use this skill when adding, updating, inspecting, or removing MCP server
  connectors (GitHub, Slack, Gmail, Notion, Linear, Supabase, etc.) or managing
  per-bot connector permissions in Dots.
---

# Manage Connectors (MCP Servers)

Connectors in **Dots** use T3 Code's native MCP server system (`t3_mcp_servers_read`, `t3_mcp_server_update`) and secure secrets (`request_secret`).

## Steps

1. **Inspect existing connectors**:
   - Call `t3_mcp_servers_read` (omit `projectId` for environment-wide connectors, or pass `projectId` for project-scoped ones).
   - Check `registry/connectors.json` for recommended bot permissions and templates.

2. **Collect credentials securely (never in chat or files)**:
   - If the connector needs an API key, token, or OAuth client secret, call `request_secret` to obtain a `secretRef`.
   - Pass `{ "secretRef": "<ref>", "prefix": "Bearer " }` (or env `{ "secretRef": "<ref>" }`) to `t3_mcp_server_update`.

3. **Register or update the MCP server**:
   - **Account-wide connector** (all projects & bots): call `t3_mcp_server_update` with `name` and `server` (`command`/`args`/`env` OR `url`/`headers`/`oauth`), omitting `projectId`.
   - **Project-scoped connector** (only one repo or Dots): pass `projectId`. You can also pass `{ "enabled": false }` with a `projectId` to turn off an environment-wide connector for a single project.
   - **Remove a connector**: pass `server: null`.

4. **Enforce per-bot controls**:
   - Record the installed connector and each bot's tier (`allow`, `read-only`, `draft-only`, `approve-before-action`, `block`) in `registry/connectors.json` and update relevant `bots/<id>/PROFILE.md` files.
   - **Hard isolation pattern**: If a sensitive connector (e.g., Stripe, production DB, live email) must ONLY be accessible to one specific bot, create a dedicated T3 project for that bot (`t3_project_create`), enable the MCP server only on that `projectId`, and add the bot's thread to `🤖 Team` (`881288e4-8f06-419f-9fd4-cd0e7d0878aa`) via `t3_thread_group`.
