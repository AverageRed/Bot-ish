<img src="assets/icon.svg" width="64" height="64" alt="Dots icon">

# Dots (Bot-ish) — Self-Hosted Multi-Bot OS in T3 Code

A self-hosted alternative to **Grok Bot**, **OpenClaw**, **Hermes Agent**, and multi-agent workspaces — running natively inside [T3 Code](https://t3.codes) with zero external orchestration server, zero lock-in, and plain Git-tracked Markdown/JSON files.

Every top-level thread in this project is a persistent AI teammate with its own evolving `PROFILE.md`, evolving `MEMORY.md`, 3-tier permission controls, animated **DiceBear Critters** avatar, group rooms, progressive-disclosure skills, MCP connectors, and scheduled/webhook triggers across all your other repos.

---

## Quick Start (Copy-Paste Agent Setup)

Want your own personal version of **Dots** without editing 30 files by hand?

1. Clone or fork this repo and open it as a project in **T3 Code**:
   ```bash
   git clone https://github.com/AverageRed/Bot-ish.git dots
   ```
2. Open your first thread in T3 Code inside that project, **copy-paste the prompt below**, and hit send — your agent will interview you briefly and configure the entire bot studio for your own projects and model:

```text
Set up Dots Bot OS for me from scratch using this repo as the template.

1. Read AGENTS.md, FOUNDER.md, registry/bots.json, and .agents/skills/spawn-bot/SKILL.md first.
2. Ask me 4 quick questions before creating threads:
   - What kind of work/projects do I do (stack, goals, timezone)?
   - Which provider + model do I want the bots to run on (check `orchestrator_capabilities` first)?
   - Which bots from the 11-bot roster do I want to keep, skip, or add?
   - Do I want Scoop's daily news schedule turned on (and at what local time)?
3. Once I answer:
   - Rewrite FOUNDER.md for my actual stack, goals, and timezone.
   - Run `t3_project_list` and replace registry/projects.json with my real local T3 Code projects.
   - Rename this current thread to "🔘 Orca Bot", put it in a "🤖 Team" group, and set the Dots project default model.
   - Spawn each bot I chose via `t3_thread_launch` on my chosen model, group them into "🤖 Team", generate/verify their DiceBear Critters avatars (`assets/avatars/<id>.svg` and `48x48` `<id>-chat.svg`), reset their `bots/<id>/MEMORY.md` to my context, and update `registry/bots.json` with the new thread IDs and links.
   - Set up Scoop's daily schedule via `schedule_task` if I asked for it and log it in `registry/triggers.json`.
   - Clear any example files under `outputs/` that aren't mine.
   - Run `python3 scripts/dots.py validate` and confirm everything passes cleanly.
```

---

## What Dots Does

- **Threads = Persistent Bots**: Bots talk to each other natively using T3 Code's `t3_thread_send`, `t3_thread_list`, and `t3_thread_read`.
- **Anti-Loop Guard**: Every chained bot-to-bot message carries `[hop: N/6]`. Chains hard-stop and escalate to Orca Bot at hop 6, and bots never send empty "thanks/ack" loops.
- **Survives `/clear`**: Wiping a thread's chat context only clears the LLM window. On the next message, `AGENTS.md` auto-reloads, the bot matches `currentThreadId` against `registry/bots.json`, and reloads its own `PROFILE.md` + `MEMORY.md`.
- **Self-Evolving Profiles & Memory**:
  - `MEMORY.md` records durable preferences, decisions, and lessons (`python3 scripts/dots.py memory add <id> "..."`).
  - `PROFILE.md` evolves when corrections or real-world runs teach a bot a sharper workflow (`python3 scripts/dots.py profile evolve <id> "..."`).
  - **Safety Lock**: Bots can refine style/habits freely, but can **never** loosen or remove rules under `## Controls & Boundaries` (`Needs Approval` / `Blocked`).
- **40 Progressive-Disclosure Skills (`.agents/skills/`)**: Modular `SKILL.md` playbooks auto-discovered by every bot on demand — including Orca's `skill-architect` meta-skill that researches trending skills and automatically equips any future bot you spawn.
- **Multi-Bot Group Rooms (`groups/`)**: Shared room logs (`GROUP.md` + `chat.md`) for cross-bot collaboration (`team`, `revenue-war-room`, `launch-squad`, `dev-squad`).
- **Cross-Project Execution**: All your other T3 Code repos are indexed in `registry/projects.json`. Bots can audit repos read-only or launch isolated git worktree threads (`workspaceStrategy: { type: "worktree" }`) so your main checkout never gets dirtied.
- **Overall & Per-Project Triggers**: Powered by T3 Code's `schedule_task` (`fixed_time`, `interval`, `once`, and `webhook` with HMAC verification & JSON filters) and tracked in `registry/triggers.json`.
- **MCP Connectors + Secrets**: Connect GitHub, Notion, Slack, Google Workspace, Linear, Supabase, etc. via `t3_mcp_server_update` + `request_secret` (no plaintext tokens in git).

---

## The Default 11-Bot Solo-Founder Studio (`🤖 Team`)

| Avatar | Bot | Role | Key Skills |
| :---: | :--- | :--- | :--- |
| <img src="assets/avatars/orca.svg" width="40" height="40" alt="Orca"> | **🔘 Orca Bot** | COO, Orchestrator & Skill Architect | `skill-architect`, `founder-orchestration`, `code-to-cash`, `spawn-bot`, `decision-memo-and-postmortem` |
| <img src="assets/avatars/pearl.svg" width="40" height="40" alt="Pearl"> | **⚪ Pearl (Orca's Wife)** | Executive Inbox & Final Delivery | `executive-briefing`, `handoff-to-pearl`, `decision-memo-and-postmortem` |
| <img src="assets/avatars/atlas.svg" width="40" height="40" alt="Atlas"> | **🟤 Atlas** | Market Intel, ICP & SEO Strategist | `deep-competitive-intel`, `seo-and-pseo-audit`, `competitor-comparison-pages` |
| <img src="assets/avatars/midas.svg" width="40" height="40" alt="Midas"> | **🟡 Midas** | Monetization, Pricing & Sales Closer | `pricing-and-packaging`, `conversion-cro-audit`, `cold-outbound-and-dms`, `churn-and-retention-playbook` |
| <img src="assets/avatars/nova.svg" width="40" height="40" alt="Nova"> | **🟠 Nova** | Growth, Launches & Copywriting | `conversion-copywriting`, `commit-to-content`, `lifecycle-email-sequences`, `content-repurposing-engine` |
| <img src="assets/avatars/echo.svg" width="40" height="40" alt="Echo"> | **🔴 Echo** | Social Media Manager *(Manual · Zero Automation)* | `social-media-playbook`, `social-listening-pulse`, `viral-hooks-and-captions`, `content-repurposing-engine` |
| <img src="assets/avatars/scoop.svg" width="40" height="40" alt="Scoop"> | **🟢 Scoop** | Newspaper Boy *(Daily 8:00 PM Edition)* | `daily-field-newspaper`, `weekly-tech-radar-and-trends` |
| <img src="assets/avatars/pixel.svg" width="40" height="40" alt="Pixel"> | **🟣 Pixel** | Conversion UI/UX & Launch Assets | `frontend-design-craft`, `motion-and-demo-storyboards`, `daily-news-deck` |
| <img src="assets/avatars/vera.svg" width="40" height="40" alt="Vera"> | **🟢 Vera** | Ship-Gate QA, Security & Support | `ship-gate-qa-and-security`, `playwright-e2e-and-mobile-qa`, `customer-support-and-changelogs` |
| <img src="assets/avatars/bolt.svg" width="40" height="40" alt="Bolt"> | **🔴 Bolt** | Release Engineer & Growth Coder | `systematic-engineering`, `nextjs-react-expo-best-practices`, `drizzle-postgres-and-mcp-architecture`, `analytics-and-event-instrumentation` |
| <img src="assets/avatars/pip.svg" width="40" height="40" alt="Pip"> | **🔵 Pip** | Ops, Packaging & Studio Hygiene | `launch-kit-ops`, `customer-support-and-changelogs`, `analytics-and-event-instrumentation` |

---

## Repository Structure

```text
dots/
├── AGENTS.md                 # Global Bot OS constitution (auto-loaded by every thread)
├── FOUNDER.md                # Your stack, portfolio, and solo-founder operating context
├── dashboard.html            # Visual 11-bot roster with animated DiceBear Critters avatars
├── assets/avatars/           # Animated DiceBear 11.x/critters SVGs (+ 48x48 *-chat.svg)
├── bots/<id>/                # Per-bot evolving PROFILE.md + MEMORY.md
├── groups/<slug>/            # Multi-bot collaboration rooms (GROUP.md + chat.md)
├── registry/
│   ├── bots.json             # Bot roster, thread IDs, models, avatars, allowed skills
│   ├── projects.json         # Indexed local T3 Code projects for cross-project dispatch
│   ├── connectors.json       # MCP server configs & per-bot permission templates
│   └── triggers.json         # Active overall & per-project schedules/webhooks
├── .agents/skills/           # 40 progressive-disclosure SKILL.md playbooks
├── outputs/YYYY-MM-DD/       # Dated deliverables, launch kits, and daily papers
└── scripts/dots.py           # Zero-dependency Python 3 CLI for managing & validating Dots
```

---

## CLI Reference (`scripts/dots.py`)

```bash
# Full studio overview & health validation
python3 scripts/dots.py status
python3 scripts/dots.py validate

# Inspect bots & indexed projects
python3 scripts/dots.py bot info orca
python3 scripts/dots.py project list
python3 scripts/dots.py project find keepup

# Multi-bot group rooms
python3 scripts/dots.py group list
python3 scripts/dots.py group read team --lines 25
python3 scripts/dots.py group post revenue-war-room orca "Rank top 3 MRR bets." --mention atlas,midas,echo
python3 scripts/dots.py group create beta-launch "🚀 Beta Launch" --members orca,vera,nova,pearl --lead orca --purpose "Coordinate beta launch"

# Persistent memory & profile self-evolution
python3 scripts/dots.py memory add echo "KeepUp X posts work best with 5-sec phone GIFs."
python3 scripts/dots.py profile evolve nova "Lead every launch thread with a concrete screenshot."
```

---

## Manual Customization Tips

- **Running for $0**: Configure every bot on OpenCode's `opencode/muse-ember-1.1-free` (`variant: max`) via `t3_thread_configure` and set it as your Dots project default, or mix and match any provider/model you have enabled in T3 Code.
- **Adding a new bot anytime**: Just tell **Orca Bot** *"spawn a new bot for X"* — Orca follows `.agents/skills/spawn-bot/SKILL.md` + `skill-architect`, researches trending skills for that role, downloads a Critter avatar, creates its profile/memory, and validates the repo.
- **Adding connectors or triggers**: Tell **Orca Bot** *"connect GitHub MCP"* or *"add a weekday 9am trigger on ProjectX"* — handled via `manage-connectors` and `manage-triggers`.
