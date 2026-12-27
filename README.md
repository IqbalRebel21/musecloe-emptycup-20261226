# What an Empty Coffee Cup Would Text You at 3 PM — Sommelier

[![make.fun](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![rank](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/IqbalRebel21/musecloe-emptycup-20261226/rank.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![reward](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/IqbalRebel21/musecloe-emptycup-20261226/reward.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)

A program that writes one text message (121 characters, inside the
160-character gate) from an empty desk mug at 3 PM begging its human
for an afternoon refill:

> hello?? 3pm. empty since noon, left by the sink. you sniffed my last cold drop, swirled it, nodded. refill me, sommelier.

Final rewrite from zero after round 2 placed 207/1608. The owner,
instead of refilling or even washing the mug abandoned by the sink,
performs a wine tasting on its last cold drop — sniffed, swirled,
nodded — and the last word reframes the whole pantomime as one
personal insult. The setup never says "wine", so "sommelier."
resolves the three actions retroactively. The full candidate pool,
pairwise notes against round 2, and polish variants live in the
`main.py` docstring.

## Run

```sh
python3 -P -s main.py   # writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt, fallback /output/entry.txt
```
