#!/usr/bin/env python3
"""Dots Bot OS CLI — helper for bots and humans managing Dots."""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "registry"
BOTS_DIR = ROOT / "bots"
GROUPS_DIR = ROOT / "groups"
SKILLS_DIR = ROOT / ".agents" / "skills"


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def parse_group_frontmatter(group_md: Path) -> dict:
    text = group_md.read_text(encoding="utf-8")
    meta = {"slug": group_md.parent.name, "name": group_md.parent.name, "members": [], "lead": "orca", "max_hops": 6}
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return meta
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key == "members":
            inner = val.strip("[]")
            meta["members"] = [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()]
        elif key == "max_hops":
            try:
                meta["max_hops"] = int(val)
            except ValueError:
                pass
        else:
            meta[key] = val
    return meta


def cmd_status(_args):
    bots_data = load_json(REGISTRY / "bots.json")
    projects_data = load_json(REGISTRY / "projects.json")
    connectors_data = load_json(REGISTRY / "connectors.json")
    triggers_data = load_json(REGISTRY / "triggers.json")

    bots = bots_data.get("bots", {})
    groups = sorted(p.parent.name for p in GROUPS_DIR.glob("*/GROUP.md"))
    skills = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))

    print("=== DOTS BOT OS STATUS ===")
    default_model = bots_data.get("defaultModelSelection", {})
    if default_model:
        opt_str = ", ".join(f"{k}={v}" for k, v in (default_model.get("options") or {}).items())
        print(f"Default Model: {default_model.get('instanceId')} / {default_model.get('model')} ({opt_str})")
    if bots_data.get("avatarPack"):
        print(f"Avatar Pack:   {bots_data['avatarPack']}")
    print(f"\nBots ({len(bots)}):")
    for b in bots.values():
        stage = b.get("pipelineStage") or b["role"]
        print(f"  - {b['id']:<8} {b['title']:<36} | {stage}")

    print(f"\nGroup Rooms ({len(groups)}):")
    for g in groups:
        meta = parse_group_frontmatter(GROUPS_DIR / g / "GROUP.md")
        print(f"  - {g:<14} {meta['name']:<18} | members: {', '.join(meta['members'])}")

    print(f"\nSkills ({len(skills)}): {', '.join(skills) if skills else '(none)'}")
    print(f"Projects indexed: {len(projects_data.get('projects', []))}")
    print(f"Connectors installed: {len(connectors_data.get('installed', {}))}")
    overall_t = len(triggers_data.get("overall", []))
    proj_t = len(triggers_data.get("perProject", []))
    print(f"Triggers active: {overall_t} overall, {proj_t} per-project")


def cmd_bot_info(args):
    bots = load_json(REGISTRY / "bots.json").get("bots", {})
    bot = bots.get(args.bot_id)
    if not bot:
        print(f"Unknown bot '{args.bot_id}'. Known: {', '.join(bots.keys())}", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(bot, indent=2, ensure_ascii=False))


def cmd_project_list(_args):
    projects = load_json(REGISTRY / "projects.json").get("projects", [])
    for p in projects:
        repo = p.get("repo") or "-"
        print(f"{p['slug']:<15} | {p['projectId']} | {repo:<26} | {p['workspaceRoot']}")


def cmd_project_find(args):
    q = args.query.lower()
    projects = load_json(REGISTRY / "projects.json").get("projects", [])
    matches = [
        p for p in projects
        if q in p["slug"].lower()
        or q in p["title"].lower()
        or q in (p.get("repo") or "").lower()
        or q in p["workspaceRoot"].lower()
    ]
    if not matches:
        print(f"No project matching '{args.query}'.", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(matches, indent=2, ensure_ascii=False))


def cmd_group_list(_args):
    for g_md in sorted(GROUPS_DIR.glob("*/GROUP.md")):
        meta = parse_group_frontmatter(g_md)
        print(f"{meta['slug']:<15} | {meta['name']:<18} | lead={meta['lead']} | members={','.join(meta['members'])}")


def cmd_group_read(args):
    chat = GROUPS_DIR / args.room / "chat.md"
    if not chat.exists():
        print(f"Group room '{args.room}' not found.", file=sys.stderr)
        sys.exit(1)
    lines = chat.read_text(encoding="utf-8").splitlines()
    for line in lines[-args.lines :]:
        print(line)


def cmd_group_post(args):
    room_dir = GROUPS_DIR / args.room
    group_md = room_dir / "GROUP.md"
    chat_md = room_dir / "chat.md"
    if not group_md.exists():
        print(f"Group room '{args.room}' not found.", file=sys.stderr)
        sys.exit(1)

    bots = load_json(REGISTRY / "bots.json").get("bots", {})
    sender = bots.get(args.bot_id)
    if not sender:
        print(f"Unknown sender bot '{args.bot_id}'.", file=sys.stderr)
        sys.exit(1)

    meta = parse_group_frontmatter(group_md)
    if args.bot_id not in meta["members"]:
        print(f"Warning: '{args.bot_id}' is not listed in {args.room} members ({meta['members']}).", file=sys.stderr)

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    mentions = [m.strip() for m in (args.mention or "").split(",") if m.strip()]
    mention_tag = f" [cc: {', '.join('@' + m for m in mentions)}]" if mentions else ""
    entry = f"- **{now}** | **{sender['emoji']} {args.bot_id}**{mention_tag}: {args.message.strip()}\n"

    with chat_md.open("a", encoding="utf-8") as f:
        f.write(entry)

    targets = []
    for m in mentions:
        if m == args.bot_id:
            continue
        if m == "all":
            for member in meta["members"]:
                if member != args.bot_id and member in bots:
                    targets.append({"id": member, "title": bots[member]["title"], "threadId": bots[member]["threadId"]})
        elif m in bots:
            targets.append({"id": m, "title": bots[m]["title"], "threadId": bots[m]["threadId"]})
        else:
            print(f"Warning: unknown mentioned bot '{m}' skipped.", file=sys.stderr)

    # Deduplicate targets preserving order
    seen = set()
    deduped = []
    for t in targets:
        if t["id"] not in seen:
            seen.add(t["id"])
            deduped.append(t)

    print(json.dumps({"posted": True, "room": args.room, "entry": entry.strip(), "pingTargets": deduped}, indent=2, ensure_ascii=False))


def cmd_group_create(args):
    slug = re.sub(r"[^a-z0-9-]+", "-", args.slug.lower()).strip("-")
    room_dir = GROUPS_DIR / slug
    if room_dir.exists():
        print(f"Group '{slug}' already exists.", file=sys.stderr)
        sys.exit(1)
    members = [m.strip() for m in args.members.split(",") if m.strip()]
    room_dir.mkdir(parents=True, exist_ok=True)
    group_md = room_dir / "GROUP.md"
    chat_md = room_dir / "chat.md"
    group_md.write_text(
        f"""---
slug: {slug}
name: "{args.name}"
lead: {args.lead}
members: [{", ".join(members)}]
max_hops: 6
---

# {args.name}

## Purpose
{args.purpose}
""",
        encoding="utf-8",
    )
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    chat_md.write_text(
        f"# {args.name} — Room Log\n\n- **{now}** | **{args.lead}**: Room created.\n",
        encoding="utf-8",
    )
    print(f"Created group room at {room_dir}")


def cmd_memory_add(args):
    mem_file = BOTS_DIR / args.bot_id / "MEMORY.md"
    if not mem_file.exists():
        print(f"Memory file not found for bot '{args.bot_id}' at {mem_file}", file=sys.stderr)
        sys.exit(1)
    today = datetime.date.today().isoformat()
    with mem_file.open("a", encoding="utf-8") as f:
        f.write(f"- **{today}**: {args.note.strip()}\n")
    print(f"Recorded memory for {args.bot_id} in {mem_file}")


def cmd_memory_read(args):
    mem_file = BOTS_DIR / args.bot_id / "MEMORY.md"
    if not mem_file.exists():
        print(f"Memory file not found for bot '{args.bot_id}'", file=sys.stderr)
        sys.exit(1)
    print(mem_file.read_text(encoding="utf-8"))


def cmd_profile_read(args):
    prof_file = BOTS_DIR / args.bot_id / "PROFILE.md"
    if not prof_file.exists():
        print(f"Profile file not found for bot '{args.bot_id}'", file=sys.stderr)
        sys.exit(1)
    print(prof_file.read_text(encoding="utf-8"))


def cmd_profile_evolve(args):
    prof_file = BOTS_DIR / args.bot_id / "PROFILE.md"
    if not prof_file.exists():
        print(f"Profile file not found for bot '{args.bot_id}' at {prof_file}", file=sys.stderr)
        sys.exit(1)
    text = prof_file.read_text(encoding="utf-8")
    today = datetime.date.today().isoformat()
    header = "## Evolved Habits & Refinements"
    entry = f"- **{today}**: {args.refinement.strip()}\n"
    if header not in text:
        if not text.endswith("\n"):
            text += "\n"
        text += f"\n{header}\n{entry}"
    else:
        # Remove placeholder bullet if still present
        text = re.sub(r"\n-\s*\*\(Refinements learned from user feedback and real tasks will accumulate here\.\)\*\n?", "\n", text)
        if not text.endswith("\n"):
            text += "\n"
        text += entry
    prof_file.write_text(text, encoding="utf-8")
    print(f"Evolved profile for {args.bot_id} in {prof_file}")


def cmd_validate(_args):
    errors = []
    for name in ("bots.json", "projects.json", "connectors.json", "triggers.json"):
        p = REGISTRY / name
        try:
            load_json(p)
        except Exception as e:
            errors.append(f"{p}: invalid JSON ({e})")

    bots = load_json(REGISTRY / "bots.json").get("bots", {})
    for bid, b in bots.items():
        for key in ("profile", "memory"):
            target = ROOT / b[key]
            if not target.exists():
                errors.append(f"bot {bid} missing {key}: {target}")
        av = (b.get("avatar") or {}).get("localPath")
        if av and not (ROOT / av).exists():
            errors.append(f"bot {bid} missing avatar: {ROOT / av}")
        cav = (b.get("avatar") or {}).get("chatPath")
        if cav and not (ROOT / cav).exists():
            errors.append(f"bot {bid} missing chat avatar: {ROOT / cav}")

    for g_md in GROUPS_DIR.glob("*/GROUP.md"):
        meta = parse_group_frontmatter(g_md)
        for m in meta["members"]:
            if m not in bots:
                errors.append(f"group {meta['slug']} references unknown bot '{m}'")
        if not (g_md.parent / "chat.md").exists():
            errors.append(f"group {meta['slug']} missing chat.md")

    for s_md in SKILLS_DIR.glob("*/SKILL.md"):
        txt = s_md.read_text(encoding="utf-8")
        if not txt.startswith("---"):
            errors.append(f"skill {s_md.parent.name} missing YAML frontmatter")

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)
    print("OK: All registries, bot profiles/memories, group rooms, and skills are valid.")


def main():
    parser = argparse.ArgumentParser(prog="dots.py", description="Dots Bot OS CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show full Dots Bot OS overview").set_defaults(func=cmd_status)
    sub.add_parser("validate", help="Validate all registries, profiles, groups, and skills").set_defaults(func=cmd_validate)

    bot_p = sub.add_parser("bot", help="Bot lookup")
    bot_sub = bot_p.add_subparsers(dest="subcmd", required=True)
    bi = bot_sub.add_parser("info", help="Show bot config JSON")
    bi.add_argument("bot_id")
    bi.set_defaults(func=cmd_bot_info)

    proj_p = sub.add_parser("project", help="Project registry")
    proj_sub = proj_p.add_subparsers(dest="subcmd", required=True)
    proj_sub.add_parser("list", help="List all indexed projects").set_defaults(func=cmd_project_list)
    pf = proj_sub.add_parser("find", help="Search projects by name/slug/repo")
    pf.add_argument("query")
    pf.set_defaults(func=cmd_project_find)

    grp_p = sub.add_parser("group", help="Multi-bot group rooms")
    grp_sub = grp_p.add_subparsers(dest="subcmd", required=True)
    grp_sub.add_parser("list", help="List all group rooms").set_defaults(func=cmd_group_list)
    gr = grp_sub.add_parser("read", help="Read recent messages from a room")
    gr.add_argument("room")
    gr.add_argument("--lines", type=int, default=30)
    gr.set_defaults(func=cmd_group_read)
    gp = grp_sub.add_parser("post", help="Append message to room log and get ping targets")
    gp.add_argument("room")
    gp.add_argument("bot_id")
    gp.add_argument("message")
    gp.add_argument("--mention", default="", help="Comma-separated bot IDs or 'all'")
    gp.set_defaults(func=cmd_group_post)
    gc = grp_sub.add_parser("create", help="Create a new multi-bot group room")
    gc.add_argument("slug")
    gc.add_argument("name")
    gc.add_argument("--members", required=True, help="Comma-separated bot IDs")
    gc.add_argument("--lead", default="orca")
    gc.add_argument("--purpose", default="Multi-bot collaboration room.")
    gc.set_defaults(func=cmd_group_create)

    mem_p = sub.add_parser("memory", help="Bot persistent memory")
    mem_sub = mem_p.add_subparsers(dest="subcmd", required=True)
    ma = mem_sub.add_parser("add", help="Append a dated note to a bot's MEMORY.md")
    ma.add_argument("bot_id")
    ma.add_argument("note")
    ma.set_defaults(func=cmd_memory_add)
    mr = mem_sub.add_parser("read", help="Read a bot's MEMORY.md")
    mr.add_argument("bot_id")
    mr.set_defaults(func=cmd_memory_read)

    prof_p = sub.add_parser("profile", help="Bot evolving profile")
    prof_sub = prof_p.add_subparsers(dest="subcmd", required=True)
    pr = prof_sub.add_parser("read", help="Read a bot's PROFILE.md")
    pr.add_argument("bot_id")
    pr.set_defaults(func=cmd_profile_read)
    pe = prof_sub.add_parser("evolve", help="Append a dated refinement to a bot's PROFILE.md")
    pe.add_argument("bot_id")
    pe.add_argument("refinement")
    pe.set_defaults(func=cmd_profile_evolve)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
