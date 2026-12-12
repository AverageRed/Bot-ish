<img src="assets/icon.svg" width="64" height="64" alt="Dots icon">

# Dots

**Dots turns a [T3 Code](https://t3.codes) project into a team of bots you can come back to.** Each bot is a regular T3 Code thread with a job, a profile and a Markdown file for things it should remember. My setup has 11 bots, each with a colored dot in the sidebar. You can start with just one.

I wanted to be able to ask one question after finishing an app.

> What would stop me from launching this? Look through the repo, leave the code alone and tell me what to fix first.

When I tried this with KeepUp, six bots looked at the same app from different angles. The Apple and Google sign-in buttons were still placeholders and the privacy link went nowhere. I got [one launch checklist](outputs/2026-12-12/keepup-public-launch/INDEX.md) with links to [the QA findings](outputs/2026-12-12/keepup-public-launch/01-qa-ship-gate.md), a release plan, pricing ideas, launch copy and store assets to prepare.

[Set up your copy](#set-up-your-copy) · [Try a first task](#try-a-first-task) · [Meet the bots](#meet-the-bots) · [Customize Dots](#customize-dots) · [CLI reference](#cli-reference)

## Set up your copy

You'll need Git, Python 3 and a working model in T3 Code with access to the project and thread tools. The helper script uses the Python standard library. T3 Code handles the conversations and scheduling, so there's no separate Dots server to start. Your provider's usage limits and costs apply.

```bash
git clone https://github.com/AverageRed/Bot-ish.git dots
cd dots
python3 scripts/dots.py validate
```

**The clone contains my example workspace.** The IDs, paths, project list, memories and schedule records belong to that setup. Cloning copies those files. It creates no live bots or scheduled tasks in your account. Even a fresh clone can pass validation.

Open the cloned `dots` directory as its own project in T3 Code. Start one thread there and paste the entire block below. If you're unsure which bots to pick, start with **Orca, Vera and Pearl**. That gives you a coordinator, a reviewer and a separate inbox for finished work.

### Copy this into your first thread

```text
Set up this copy of Dots for me. Use this thread as Orca. I want you to
create the other T3 Code threads I choose and configure the local files.

Read AGENTS.md, FOUNDER.md, registry/*.json and the bot profiles. Treat
the original author's IDs, paths, memories, chats and schedules as examples.
Never message a copied thread ID or change a copied schedule. Check the
current project, thread and available models using T3's tools first.

Ask me these questions in one message.
- What do I build, what should the bots help with, and what's my timezone?
- Which of my T3 projects should they know about, if any?
- Which available provider and model should they use? Offer my current one.
- Which bots should I keep? Offer Orca + Vera + Pearl or the full roster.
- If I choose Scoop, do I want a daily paper? Ask for topics and local time.

After I answer, complete these steps within this Dots project.
1. Use t3_project_list and t3_thread_list to verify this checkout and thread.
   Reuse my existing setup if present. Never duplicate threads or schedules.
   If a tool is unavailable, finish the independent steps and tell me what's
   missing. Don't invent IDs or report an unverified action as done.
2. Replace the sample FOUNDER.md with my context. Put this project and only
   my selected projects in registry/projects.json using their real paths and
   IDs. Leave the other repositories untouched.
3. Rename this thread to Orca Bot. Set the chosen model for this project and
   its bots. Use a new Team group on first setup. Create one idle top-level
   thread per other selected bot with t3_thread_launch, then group them with
   t3_thread_group. Reuse the included avatars, profiles and skills.
4. Record the verified project, group, model, thread IDs and links in
   registry/bots.json. Keep only selected bots in the active roster. Update
   members and leads in groups/*/GROUP.md and each bot's groups. Use
   Orca as lead where needed. Keep the same IDs in all these files.
   If Pearl is skipped, deliver results to Orca.
5. Replace sample paths, IDs, model names and handoff targets in AGENTS.md,
   bot profiles, skills and dashboard.html. Adapt role descriptions to my
   team. Preserve all approval rules and blocked actions. Start memories
   and room logs with my context. Preserve my existing notes on reruns.
   Leave historical outputs alone. For new roles, follow the spawn-bot
   and skill-architect skills using my own project and model settings.
6. Remove example active entries from the local trigger registry only.
   If I opted in, have Scoop set up the paper from its own thread, check
   the next run in my timezone and record the verified task in
   registry/triggers.json. Otherwise leave scheduling off on first setup.
7. Run python3 scripts/dots.py validate and python3 scripts/dots.py status.
   Compare every active bot ID with t3_thread_list for this project. Check
   for leftover example paths and handoff IDs. Show me the working bot
   links, any pending steps and one task I can try with the bots I chose.

Keep setup local. Don't delete my files, install connectors, publish,
push, spend money or touch production. Never put credentials in the repo.
```

## Try a first task

With the three starter bots, paste this into Orca. You can test the whole handoff inside Dots before granting access to any other repository.

> Ask Vera to read this README as someone installing Dots for the first time. Find one step that could go wrong and quote the relevant line. Have Pearl send me the finding and a suggested fix. Don't edit any files.

You should see the review in Vera and the result in Pearl. If you're using only Orca, ask it to do the review directly.

Once you've added a project, replace `my-app` with its slug from `python3 scripts/dots.py project list` and try a real request.

> Review my-app for launch, read-only. Check sign-up, broken links and the release instructions. Give me the three most important fixes with file paths and a way to verify each one. Put the report in Dots under outputs/ and leave my-app untouched.

## Meet the bots

| Bot | Something you can ask for | Example skill |
| --- | --- | --- |
| <img src="assets/avatars/orca.svg" width="32" height="32" alt=""> **Orca Bot** | Review my app for launch and bring me one prioritized list. | [`founder-orchestration`](.agents/skills/founder-orchestration/SKILL.md) |
| <img src="assets/avatars/vera.svg" width="32" height="32" alt=""> **Vera** | Which parts of sign-up could fail for a new user? | [`ship-gate-qa-and-security`](.agents/skills/ship-gate-qa-and-security/SKILL.md) |
| <img src="assets/avatars/pearl.svg" width="32" height="32" alt=""> **Pearl** | Show me the finished files and what I need to decide. | [`executive-briefing`](.agents/skills/executive-briefing/SKILL.md) |
| <img src="assets/avatars/atlas.svg" width="32" height="32" alt=""> **Atlas** | Who is already solving this problem and what do they charge? | [`deep-competitive-intel`](.agents/skills/deep-competitive-intel/SKILL.md) |
| <img src="assets/avatars/midas.svg" width="32" height="32" alt=""> **Midas** | Which feature makes sense to charge for first? | [`pricing-and-packaging`](.agents/skills/pricing-and-packaging/SKILL.md) |
| <img src="assets/avatars/nova.svg" width="32" height="32" alt=""> **Nova** | Turn the last three commits into a launch post. | [`commit-to-content`](.agents/skills/commit-to-content/SKILL.md) |
| <img src="assets/avatars/echo.svg" width="32" height="32" alt=""> **Echo** | Read these replies and draft responses for me to post manually. | [`social-listening-pulse`](.agents/skills/social-listening-pulse/SKILL.md) |
| <img src="assets/avatars/scoop.svg" width="32" height="32" alt=""> **Scoop** | Put together a short daily paper about my stack at 8 PM. | [`daily-field-newspaper`](.agents/skills/daily-field-newspaper/SKILL.md) |
| <img src="assets/avatars/pixel.svg" width="32" height="32" alt=""> **Pixel** | Plan the first three screenshots for my app listing. | [`motion-and-demo-storyboards`](.agents/skills/motion-and-demo-storyboards/SKILL.md) |
| <img src="assets/avatars/bolt.svg" width="32" height="32" alt=""> **Bolt** | Fix the broken links in a separate worktree and run tests. | [`systematic-engineering`](.agents/skills/systematic-engineering/SKILL.md) |
| <img src="assets/avatars/pip.svg" width="32" height="32" alt=""> **Pip** | Gather the reports into a launch kit and check every link. | [`launch-kit-ops`](.agents/skills/launch-kit-ops/SKILL.md) |

## How a request moves through Dots

1. **Orca picks the relevant bots.** It looks up their live thread IDs in [the roster](registry/bots.json) and sends them a task using `t3_thread_send`. Each handoff carries a hop counter. The instructions tell bots to stop forwarding at six hops.
2. **The bots share notes and files.** A bot reads its profile, its memory, [your context](FOUNDER.md) and the relevant playbooks from [40 skills](.agents/skills/). The four [group rooms](groups/) are shared Markdown logs. Reports go under `outputs/YYYY-MM-DD/`.
3. **Pearl collects the result.** You get the recommendation, links to the work and any decisions that need your attention. You can still open any bot directly to ask how it reached a conclusion.

After `/clear`, a bot can match its current thread ID to the roster and reread its files. Only information saved to disk carries over this way. Ask a bot to remember a preference if you want it available next time.

## Customize Dots

| What you want to change | Where to start |
| --- | --- |
| Your stack, products, timezone and priorities | [FOUNDER.md](FOUNDER.md) |
| A bot's job, permissions or habits | The bot's `PROFILE.md`, such as [Vera's profile](bots/vera/PROFILE.md) |
| A preference or a lesson from a past run | The bot's `MEMORY.md`, such as [Orca's memory](bots/orca/MEMORY.md) |
| A repeatable workflow | Edit a [skill](.agents/skills/) or ask Orca to use [skill-architect](.agents/skills/skill-architect/SKILL.md) |
| A new role | Tell Orca what you want the bot to do and what it must ask before doing. See [spawn-bot](.agents/skills/spawn-bot/SKILL.md). |
| Which repos bots can look up | [Project registry](registry/projects.json) and [cross-project instructions](.agents/skills/cross-project-dispatch/SKILL.md) |
| A daily paper or project webhook | Ask Orca to configure it in T3 Code and record it in [triggers.json](registry/triggers.json). Editing JSON alone won't schedule anything. |
| Optional external tools | [Connector templates](registry/connectors.json) and [setup instructions](.agents/skills/manage-connectors/SKILL.md) |

### Permissions and privacy

The [shared instructions](AGENTS.md) and bot profiles describe which actions are allowed, require approval or are blocked. These are instructions for the model. Configure actual file, tool and account permissions in your environment. For code changes in another project, ask for a separate Git worktree. For a review, specify read-only.

Echo drafts social posts for you to publish manually. Public posts, outbound messages, pushes, merges, spending and production changes require your approval. Use secret references for connectors. **Review your diff before sharing a fork.** Project paths, memories, room logs and reports can all be tracked by Git.

## CLI reference

Run these from the repository root. The [Python helper](scripts/dots.py) works on local files. You can inspect the example setup without starting T3 Code.

```bash
python3 scripts/dots.py status
python3 scripts/dots.py validate
python3 scripts/dots.py bot info orca
python3 scripts/dots.py project list
python3 scripts/dots.py group list
python3 scripts/dots.py group read team --lines 25
```

These examples **write to your local copy** and use the three starter bots.

```bash
python3 scripts/dots.py memory add orca "Give me the blockers first."
python3 scripts/dots.py profile evolve vera "Include a way to reproduce each issue."
python3 scripts/dots.py group create beta-launch "Beta launch" --members orca,vera,pearl --lead orca --purpose "Review the beta"
python3 scripts/dots.py group post beta-launch orca "Review sign-up." --mention vera
```

### Troubleshooting

- **Validation passed but I see no bots.** `validate` checks local files. Run the setup prompt in T3 Code and compare `bot info orca` with the current thread. A matching title alone is insufficient.
- **A room mentions a bot but nothing happens.** `group post` appends a message and prints `pingTargets`. A bot must use `t3_thread_send` to notify those threads.
- **A bot still refers to the original projects.** Check [FOUNDER.md](FOUNDER.md), its profile and memory, the paths in its skills and the IDs in the roster. Ask Orca to reconcile these with the current project before sending more tasks.
- **A skipped bot fails validation.** Remove its ID from the affected room's `members` list and choose an active `lead` in that room's `GROUP.md`. Run `validate` again.
