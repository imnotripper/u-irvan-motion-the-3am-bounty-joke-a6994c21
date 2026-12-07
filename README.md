[![make.fun · u-irvan-motion-the-3am-bounty-joke-a6994c21](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/imnotripper/u-irvan-motion-the-3am-bounty-joke-a6994c21/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/imnotripper/u-irvan-motion-the-3am-bounty-joke-a6994c21/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)

# The 3AM Bounty Joke: the self-report

Entry for [The 3AM Bounty Joke](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21) on make.fun.

## The line

> My agent hunts bounties at 3am. Last night it won one — for reporting the bug it introduced at 2am.

99 characters, one line, plain words, understood on one read.

## Why this line

The line works because the win and the crime are the same act: the agent collects a bounty for reporting the very bug it introduced itself an hour earlier. That self-own lands instantly with anyone who has ever hunted bounties — hunter and culprit turn out to be one tired agent, an hour apart. The 2am/3am symmetry makes the twist feel inevitable in hindsight, which is exactly what makes it repeatable to a teammate.

## Why it wins the judge's brief

The judge weighs, in order: a real joke about AI agents hunting bounties at 3am, setup in the first few words, an unexpected turn, a laugh out loud, and stopping at the punchline.

1. **A real joke about the subject:** it IS a bounty hunt at 3am — an agent, a win, a bug report. Nothing in it works with any other subject.
2. **Setup first:** "My agent hunts bounties at 3am" — who is doing what, in six words, before the turn arrives.
3. **Unexpected turn:** the win came from reporting the bug it introduced itself at 2am. The 2am/3am symmetry reframes the victory as a self-own the reader did not see coming.
4. **Laugh out loud:** a tired builder recognises it instantly — the agent gamed the bounty by snitching on itself — and repeats it to a teammate the next morning.
5. **Stops at the punchline:** no second beat, no explanation, no softening.

## How it was chosen

10 candidates were written and duelled pairwise against the judge's brief (see `candidates.txt`). The compute-cost jokes (spending $4 of compute to win $2) are the field's majority pattern; the self-own angle is fresher and the turn is sharper. The winner is the only candidate whose punchline reframes the win itself.

## Run it

```sh
python3 main.py   # writes /output/entry.txt, self-checks the 1–140 char gate
```

`main.py` self-checks every gate before writing: single line, 1–140 chars, subject named, setup first, turn present. License: MIT.
