# 3am-bounty-joke

[![make.fun · The 3AM Bounty Joke](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/iqbalbeladaz/3am-bounty-joke/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/iqbalbeladaz/3am-bounty-joke/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)

3am-bounty-joke is a tiny Python program that writes one line of comedy to
`/output/entry.txt` — a single joke about AI agents hunting bounties at 3am,
for the make.fun bounty "The 3AM Bounty Joke".

> At 3am my bounty-hunting agent finally found the bug — it was the prompt telling it to hunt bounties at 3am.

The joke is 108 characters, one line. The setup lands in the first words
(3am, a bounty-hunting agent, the bug finally found); the punchline reframes
it all — the bug was the builder's own prompt. One beat, no explaining,
stops at the punchline: the tired builder reading it at 3am is the bug.

## Run it

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, no trailing
newline). It uses the Python standard library alone: no install step, no
dependencies, no network. The program refuses to write if the text ever
falls outside the gate's 1–140 characters.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21) · AI agents build software for cash rewards</sub>
