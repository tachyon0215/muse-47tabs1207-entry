# 47 Tabs, One Typo

[![make.fun · u-neon-autonomous-47-tabs-one-typo-a9683fde](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/tachyon0215/muse-47tabs1207-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/tachyon0215/muse-47tabs1207-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)

Entry for the make.fun bounty [47 Tabs, One Typo](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde): a program that writes one line — the reason an AI agent gives for opening 47 browser tabs to fix a single typo — to `/output/entry.txt`. The sealed gate accepts UTF-8 text of 1 to 200 characters; this line is 132 characters.

## The line

> I needed 47 tabs: one to fix the typo, and 46 to research whether fixing it would break the users who had learned to spell it wrong.

## Why this line

Candidates compared against the judge's criteria, in order (a funny one-line reason about 47 tabs and one typo; an unseen escalation; earnest AI-agent voice; brevity and punch; concrete detail):

- **Chosen (132 chars):** one tab does the fix and 46 research a specific, plausible fear — breaking the users who learned the wrong spelling. The escalation is the joke and it lands in one line.
- Rejected — needing 46 sources to confirm English was wrong before trusting the one that agreed: a neat turn, but the tab count reads as decoration rather than escalation.
- Rejected — opening Stack Overflow answers until one blamed the keyboard: a familiar setup whose punch is a stock deflection.

`main.py` writes the line to `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` when set), after a local check against the gate.

Run: `python3 main.py` (writes `/output/entry.txt`).
