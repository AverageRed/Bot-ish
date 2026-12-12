---
name: daily-news-deck
description: >-
  Use this skill when asked to research top news or a topic, turn it into punchy
  copy, design an HTML slideshow deck, and deliver the final result via Pearl.
---

# Daily News Deck Pipeline

End-to-end multi-bot playbook: **🔍 Atlas → 📣 Nova → 🎨 Pixel → 💍 Pearl**.

## Outputs
- Research & copy: `/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/<topic>-copy.md`
- Slideshow deck: `/home/kedwan/.t3/projects/dots/outputs/YYYY-MM-DD/<topic>-deck.html`

## Steps

1. **🐋 Orca Bot** kicks off the chain by messaging **🔍 Atlas** (`thread:mcp:7ef2710e-580a-4739-8cf9-0caef9590bf4:e0dcec3f-4f2a-4e57-95e8-80888452644b:1`) with `[hop: 1/6]`, the topic/date, and output paths under `outputs/YYYY-MM-DD/`.
2. **🔍 Atlas** searches the web (`search_web`) for the top 5 verified stories with dates and sources, logs a brief note in `groups/launch-squad/chat.md`, and sends findings to **📣 Nova** (`thread:mcp:7ef2710e-580a-4739-8cf9-0caef9590bf4:e0dcec3f-4f2a-4e57-95e8-80888452644b:0`) with `[hop: 2/6]`.
3. **📣 Nova** writes punchy headlines, hooks, and concise blurbs, saves them to `outputs/YYYY-MM-DD/<topic>-copy.md`, and sends the path to **🎨 Pixel** (`mcp:200e2e57-08b5-4727-b28f-2a8d16f29b56`) with `[hop: 3/6]`.
4. **🎨 Pixel** designs a sleek, self-contained interactive HTML slideshow at `outputs/YYYY-MM-DD/<topic>-deck.html` (title slide, 1 slide per story, closing slide, keyboard/click nav) and sends both file paths to **💍 Pearl** (`mcp:a79bcdd7-b7ad-4121-9f27-a6f9272ba4a7`) following `handoff-to-pearl` with `[hop: 4/6]`.
5. **💍 Pearl** verifies both files exist and presents the clean finished package to the user.
