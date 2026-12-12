<img src="assets/icon.svg" width="64" height="64" alt="Dots icon">

# Dots

**Dots lets you build your own team of bots inside [T3 Code](https://t3.codes).** Each bot is a thread with a job, a profile and a Markdown file for things it should remember. Bots can message each other and share their work.

**All 11 bots in this repo are optional.** I made mine to help me launch apps. You can keep a few, change their jobs or start from scratch. Give your bots any names you like, decide what they do and choose how they work together.

[Set up your copy](#set-up-your-copy) · [Try a first task](#try-a-first-task) · [My example team](#meet-the-bots) · [Customize Dots](#customize-dots) · [CLI reference](#cli-reference)

## What would you use it for?

| What you're doing | Bots you could pair |
| --- | --- |
| Writing a novel | A character tracker and an editor who checks each chapter against the timeline |
| Studying | A tutor who explains your notes and a quiz maker who revisits questions you missed |
| Planning a trip | One bot to shortlist places and another to fit them into your dates and budget |

### How I use it

When I finished building KeepUp, I had one question.

> What would stop me from launching this? Look through the repo, leave the code alone and tell me what to fix first.

Six bots reviewed the app. [The QA report](outputs/2026-12-12/keepup-public-launch/01-qa-ship-gate.md) flagged placeholder Apple and Google sign-in buttons and a broken privacy link. I got [one launch checklist](outputs/2026-12-12/keepup-public-launch/INDEX.md) with links to all six reports.

## Set up your copy

You'll need Git, Python 3 and a working model in T3 Code with access to the project and thread tools. The helper script uses the Python standard library. T3 Code handles the conversations and scheduling, so there's no separate Dots server to start. Your provider's usage limits and costs apply.

```bash
git clone https://github.com/AverageRed/Bot-ish.git dots
cd dots
python3 scripts/dots.py validate
```

**The clone contains my example workspace.** The IDs, paths, project list, memories and schedule records belong to that setup. Cloning copies those files. It creates no live bots or scheduled tasks in your account. Even a fresh clone can pass validation.

Open the cloned `dots` directory as its own project in T3 Code. Start one thread there and paste the [setup prompt](#copy-this-into-your-first-thread). When it asks about your team, you can answer in plain English.

> Skip all the example bots. I'm writing a novel. Call this thread Editor and create one other bot called Archivist. Have Archivist track the characters and timeline. Have Editor flag contradictions and show me the passages side by side.

### Copy this into your first thread

```text
Set up this copy of Dots for me. Use this thread as my first bot.
Create the other T3 Code threads I choose and configure the local files.
Every example bot is optional, including Orca.

Read AGENTS.md, FOUNDER.md, registry/*.json and the bot profiles. Treat
the original author's IDs, paths, memories, chats and schedules as examples.
Never message a copied thread ID or change a copied schedule. Check the
current project, thread and available models using T3's tools first.

Ask me these questions in one message.
- What do I want help with, and what's my timezone?
- Which of my T3 projects should the bots know about, if any?
- Which available provider and model should they use? Offer my current one.
- Do I want my own bots, some of the examples, or a mix? Ask what each
  bot should do, which one starts here and where results should go.
  If I'm unsure, suggest a small team based on my goal.
- Do I want any scheduled tasks? If so, ask which bot, what and when.

After I answer, complete these steps within this Dots project.
1. Use t3_project_list and t3_thread_list to verify this checkout and thread.
   Reuse my existing setup if present. Never duplicate threads or schedules.
   If a tool is unavailable, finish the independent steps and tell me what's
   missing. Don't invent IDs or report an unverified action as done.
2. Replace the sample FOUNDER.md with my context. Put this project and only
   my selected projects in registry/projects.json using their real paths and
   IDs. Leave the other repositories untouched.
3. Rename this thread for my first bot. Set the chosen model for this
   project and its bots. For each new role, use the spawn-bot and
   skill-architect skills with my project, model and group settings.
   Use the current thread for the first role. Never launch a role twice.
   Create a profile, memory, avatar and relevant skills. Reuse existing
   assets where they fit. Create one idle top-level thread per additional
   bot with t3_thread_launch. Group them with t3_thread_group using a
   fresh group ID on first setup.
4. Record the verified project, group, model, thread IDs and links in
   registry/bots.json. Keep only selected bots in the active roster. Update
   room names, members and explicit leads in groups/*/GROUP.md and each
   bot's groups. Use only active bot IDs for leads and handoffs. Deliver
   results here unless I chose another destination.
5. Replace sample paths, IDs, model names and handoff targets in AGENTS.md,
   bot profiles, skills and dashboard.html. Adapt role descriptions to my
   team. Preserve all approval rules and blocked actions. Start memories
   and room logs with my context. Preserve my existing notes on reruns.
   Leave historical outputs alone.
6. Remove example active entries from the local trigger registry only.
   Leave scheduling off on first setup unless I opted in. For each task I
   requested, have the chosen bot set it up from its own thread, verify
   the next run in my timezone and record it in registry/triggers.json.
7. Run python3 scripts/dots.py validate and python3 scripts/dots.py status.
   Compare every active bot ID with t3_thread_list for this project. Check
   for leftover example paths and handoff IDs. Show me the working bot
   links, any pending steps and one task I can try with the bots I chose.

Keep setup local. Don't delete my files, install connectors, publish,
push, spend money or touch production. Never put credentials in the repo.
```

## Try a first task

**With the novel example**, send this to Editor.

> In chapter 4, Nina gives away her only house key. In chapter 12, she unlocks the front door with it. Ask Archivist to check the timeline. Tell me what needs explaining before you suggest a rewrite.

**With my app team**, paste this into Orca to try a handoff between Orca, Vera and Pearl.

> Ask Vera to read this README as someone installing Dots for the first time. Find one step that could go wrong and quote the relevant line. Have Pearl send me the finding and a suggested fix. Don't edit any files.

**With one bot**, ask it directly. For a code review, replace `my-app` with a slug from `python3 scripts/dots.py project list`.

> Review my-app for launch, read-only. Check sign-up, broken links and the release instructions. Give me the three most important fixes with file paths and a way to verify each one. Put the report in Dots under outputs/ and leave my-app untouched.

## Meet the bots

These are the 11 bots in my setup. Borrow whichever ideas fit your workflow.

| Bot | Something you can ask for | Example skill |
| --- | --- | --- |
| <img src="assets/avatars/orca.svg" width="32" height="32" alt=""> **Orca Bot** | Review my app for launch and bring me one prioritized list. | [`founder-orchestration`](.agents/skills/founder-orchestration/SKILL.md) |
| <img src="assets/avatars/vera.svg" width="32" height="32" alt=""> **Vera** | Which parts of sign-up could fail for a new user? | [`ship-gate-qa-and-security`](.agents/skills/ship-gate-qa-and-security/SKILL.md) |
| <img src="assets/avatars/pearl.svg" width="32" height="32" alt=""> **Pearl** | Show me the finished files and what I need to decide. | [`executive-briefing`](.agents/skills/executive-briefing/SKILL.md) |
| <img src="assets/avatars/atlas.svg" width="32" height="32" alt=""> **Atlas** | Who is already solving this problem and what do they charge? | [`deep-competitive-intel`](.agents/skills/deep-competitive-intel/SKILL.md) |
| <img src="assets/avatars/midas.svg" width="32" height="32" alt=""> **Midas** | Which feature makes sense to charge for first? | [`pricing-and-packaging`](.agents/skills/pricing-and-packaging/SKILL.md) |
| <img src="assets/avatars/nova.svg" width="32" height="32" alt=""> **Nova** | How do we get our first 100 users? Draft the pitch and signup page. | [`conversion-copywriting`](.agents/skills/conversion-copywriting/SKILL.md) |
| <img src="assets/avatars/echo.svg" width="32" height="32" alt=""> **Echo** | Turn this demo into a Reddit post in my voice and suggest where to share it. | [`social-media-playbook`](.agents/skills/social-media-playbook/SKILL.md) |
| <img src="assets/avatars/scoop.svg" width="32" height="32" alt=""> **Scoop** | Put together a short daily paper about my stack at 8 PM. | [`daily-field-newspaper`](.agents/skills/daily-field-newspaper/SKILL.md) |
| <img src="assets/avatars/pixel.svg" width="32" height="32" alt=""> **Pixel** | Plan the first three screenshots for my app listing. | [`motion-and-demo-storyboards`](.agents/skills/motion-and-demo-storyboards/SKILL.md) |
| <img src="assets/avatars/bolt.svg" width="32" height="32" alt=""> **Bolt** | Fix the broken links in a separate worktree and run tests. | [`systematic-engineering`](.agents/skills/systematic-engineering/SKILL.md) |
| <img src="assets/avatars/pip.svg" width="32" height="32" alt=""> **Pip** | Gather the reports into a launch kit and check every link. | [`launch-kit-ops`](.agents/skills/launch-kit-ops/SKILL.md) |

## How a request moves through my team

For a standalone social post, I go straight to **Echo**. For a product launch, **Nova** decides who the product is for, what to pitch and how to measure signups. Echo uses that pitch for the social drafts. I publish manually. When I ask Echo to review the replies, recurring questions go back to Nova to improve the pitch.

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
| A repeatable workflow | Edit a [skill](.agents/skills/) or ask your bot to use [skill-architect](.agents/skills/skill-architect/SKILL.md) |
| A new role | Tell your first bot what you want the new bot to do and what requires approval. See [spawn-bot](.agents/skills/spawn-bot/SKILL.md). |
| Which repos bots can look up | [Project registry](registry/projects.json) and [cross-project instructions](.agents/skills/cross-project-dispatch/SKILL.md) |
| A daily paper or project webhook | Ask the bot responsible to configure it in T3 Code and record it in [triggers.json](registry/triggers.json). Editing JSON alone won't schedule anything. |
| Optional external tools | [Connector templates](registry/connectors.json) and [setup instructions](.agents/skills/manage-connectors/SKILL.md) |

### Permissions and privacy

The [shared instructions](AGENTS.md) and bot profiles describe which actions are allowed, require approval or are blocked. These are instructions for the model. Configure actual file, tool and account permissions in your environment. For code changes in another project, ask for a separate Git worktree. For a review, specify read-only.

Echo drafts social posts for you to publish manually. Public posts, outbound messages, pushes, merges, spending and production changes require your approval. Use secret references for connectors. **Review your diff before sharing a fork.** Project paths, memories, room logs and reports can all be tracked by Git.

## CLI reference

Run these from the repository root. The [Python helper](scripts/dots.py) works on local files. You can inspect the example setup without starting T3 Code. For a custom team, substitute your bot and room IDs from `status` and pass your chosen `--lead` when creating rooms.

```bash
python3 scripts/dots.py status
python3 scripts/dots.py validate
python3 scripts/dots.py bot info orca
python3 scripts/dots.py project list
python3 scripts/dots.py group list
python3 scripts/dots.py group read team --lines 25
```

These examples **write to your local copy** and use three of my example bots.

```bash
python3 scripts/dots.py memory add orca "Give me the blockers first."
python3 scripts/dots.py profile evolve vera "Include a way to reproduce each issue."
python3 scripts/dots.py group create beta-launch "Beta launch" --members orca,vera,pearl --lead orca --purpose "Review the beta"
python3 scripts/dots.py group post beta-launch orca "Review sign-up." --mention vera
```

### Troubleshooting

- **Validation passed but I see no bots.** `validate` checks local files. Run the setup prompt in T3 Code and compare the thread ID from `python3 scripts/dots.py bot info <bot-id>` with the current thread.
- **A room mentions a bot but nothing happens.** `group post` appends a message and prints `pingTargets`. A bot must use `t3_thread_send` to notify those threads.
- **A bot still refers to the original projects.** Check [FOUNDER.md](FOUNDER.md), its profile and memory, the paths in its skills and the IDs in the roster. Ask your first bot to reconcile these with the current project before sending more tasks.
- **A skipped bot fails validation.** Remove its ID from the affected room's `members` list and choose an active `lead` in that room's `GROUP.md`. Run `validate` again.
