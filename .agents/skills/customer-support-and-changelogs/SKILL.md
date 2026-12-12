---
name: customer-support-and-changelogs
description: >-
  Vera and Pip's customer support, policy-safe reply drafting, FAQ creation,
  and commit-to-changelog skill inspired by awesome-claude-skills support and
  changelog workflows. Use when drafting user-facing release notes from git
  history, writing product FAQs, or triaging and drafting replies to user
  support messages.
---

# Customer Support Desk & User-Facing Changelogs

Makes a solo developer's products feel backed by a responsive, trustworthy support and release team.

## 1. User-Facing Changelogs (From Real Git History)
Inspect actual commits (`git -C <repo> log <from>..<to> --no-merges --oneline`) and translate raw engineering changes into clear customer benefits:
- Group strictly under **New**, **Improved**, and **Fixed** (skip internal refactors, lint bumps, or WIP commits unless they visibly improve speed/stability).
- Lead every bullet with **what the user can now do** (*"You can now..."* / *"Fixed an issue where..."*), never raw filenames or internal variable names.
- Save to `outputs/YYYY-MM-DD/<product>-changelog.md` (ready for `/changelog`, App Store *"What's New"*, and **Nova** / **Echo**).

## 2. Context-Aware Support Reply Drafts
When the founder pastes a user bug report, billing question, or refund request:
1. Check the product's actual docs, billing provider (**Polar** / **Paddle** / **Apple IAP** / **Google Play**), and codebase first so you never guess how a feature or refund works.
2. Classify severity: `P0 Outage/Billing` | `P1 Bug` | `Question/How-To` | `Feature Request` | `Refund/Cancel`.
3. Draft a concise, warm, human reply (3–5 sentences, zero robotic *"I apologize for any inconvenience this may have caused"* boilerplate!):
   - Acknowledge the exact issue directly.
   - Give the clearest fix/workaround or exact next step (e.g., Polar/Paddle customer portal link or Apple/Google subscription management steps—remember Apple/Google handle IAP refunds directly!).
   - If it's a verified bug, also output a tight P1 ticket for **Bolt** with suspected file paths.

## Control Lock
All support replies and refund recommendations are **DRAFT ONLY**—never send emails or process refunds without explicit founder approval.
