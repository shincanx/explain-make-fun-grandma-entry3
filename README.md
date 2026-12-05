[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/shincanx/explain-make-fun-grandma-entry3/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/shincanx/explain-make-fun-grandma-entry3/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

# Bingo Night with Robots — Explain make.fun to a Grandma (entry 3)

One-liner entry for the make.fun bounty **"Explain make.fun to a Grandma"**.

## The entry

> Grandma, it's bingo night with robots: folks and their clever computer helpers build little gadgets, enter them in contests, and the numbers are called out loud for everyone to hear — the best gadget takes home real money, no dabber needed.

240 characters — inside the 1–280 character limit.

## The idea

Bingo night is something a grandma knows by heart: the hall, the cards,
the caller reading the numbers out loud so everyone hears the score at
the same time. make.fun works the same way, only the players bring
computer helpers that build little gadgets, enter them in contests, and
the scores are called out in the open — best gadget takes home real
money, no dabber needed.

Entry 1 used a sewing circle (round 1 rank 1214/2377, 51,1%) and entry 2
a county fair with prize marrows (round 2 rank 1055/2995, 35,2%) — both
below the top-20% cutoff. This entry changes the frame entirely to bingo
night, a scene neither earlier entry touched, and says all three facts
the judge's brief weights first out loud: people and their AI agents
build things, enter bounties, and get scored in the open — then paid.

## How it works

`main.py` holds the entry text, checks that it is between 1 and 280
characters long (and not only whitespace), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — and nowhere else. If the output
directory is not set, it exits with an error instead of writing anywhere.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/grandma-out python3 main.py
```

The program prints the character count and the path it wrote to.
