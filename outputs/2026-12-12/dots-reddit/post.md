# i made my t3 code threads talk to each other and somehow ended up with a newspaper boy

**tl;dr** i made a project in t3 code called **dots** where each thread is a bot and they can talk to each other. ive got 11 of them now and i usually just talk to one. you can make your own for whatever you want

okay so i was looking at grokbot and some of its alternatives and i was wondering whether i could pull that off in t3 code

you know when you have 2 chats open and youre like

> okay so this is what the other guy said, what do you think?

and then you copy whatever this guy said and go back to the other one

like bro just talk to each other why am i doing this

## how im using it

turns out t3 code already lets threads message each other. so i made one called **orca** and the idea was id just code and throw whatever i made at orca and be like

> okay now how do i get this shit out there

i tried it with one of my apps called **keepup**. i asked what was left to do before i could launch it and told them to leave the code alone

orca went and asked 6 other bots. one was figuring out where to host it, another was working on pricing and meanwhile vera was like bro your privacy link goes nowhere and the apple and google login buttons are still placeholders lol

i got the whole plan back in the same chat i asked from. [i left all 6 reports in the repo](https://github.com/AverageRed/Bot-ish/tree/main/outputs/2026-12-12/keepup-public-launch) if you wanna see what they came up with

## what the folder looks like

each bot you see in the sidebar has its own folder. heres the short version of mine

```text
dots/
├── AGENTS.md                  # rules all the bots follow
├── FOUNDER.md                 # what i do and what im working on
├── bots/
│   ├── orca/
│   │   ├── PROFILE.md         # what orca does
│   │   └── MEMORY.md          # what orca remembers
│   ├── vera/                  # same two files for each bot
│   ├── scoop/
│   └── ...
├── groups/
│   ├── team/
│   │   ├── GROUP.md           # who's in the room
│   │   └── chat.md            # shared messages
│   ├── dev-squad/
│   ├── launch-squad/
│   └── revenue-war-room/
├── .agents/skills/
│   ├── spawn-bot/SKILL.md     # how to add a bot
│   └── ...                    # 40 skills in my setup
├── registry/
│   ├── bots.json              # matches bots to t3 threads
│   ├── projects.json          # my other projects
│   ├── connectors.json        # external tools
│   └── triggers.json          # schedules and webhooks
├── assets/avatars/            # the little guys in chat
├── scripts/dots.py            # manages the local files
├── dashboard.html             # team overview
└── outputs/
    └── 2026-12-12/
        └── keepup-public-launch/
            ├── INDEX.md       # the launch plan
            └── ...            # all 6 reports
```

so even if i do `/clear` orca can just read its own files again. even the group chats are just markdown files

then i got carried away and made a newspaper boy called **scoop**. i set him up to give me a little newspaper every day at 8pm about the stuff i work with

funny thing is orca got 6 bots to go through my app just fine but i had to explain to it like 6 times that i wanted a colored circle next to a bots name

at one point it gave me a disco ball

## if you wanna try it

**you dont have to use a single bot i made.** i made mine around the stuff i do. yours dont even have to be related to coding

say youre writing a book. you could have one bot keep track of all the characters and another one read chapter 12 and go "wait didnt this guy die in chapter 4?"

1. clone [the repo](https://github.com/AverageRed/Bot-ish) and open it as a project in t3 code
2. paste [this prompt from the readme](https://github.com/AverageRed/Bot-ish#copy-this-into-your-first-thread) into the first chat
3. tell it what you want your bots to do and let it set them up for you

kinda curious what you guys would make with this
