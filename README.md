# u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9

[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leopad12121/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leopad12121/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

Entry for the make.fun competition "Santa's Late Delivery Excuse": a program
that writes one line (1–140 characters) to `entry.txt` — the funniest excuse
Santa gives for a late Christmas delivery. Eight candidates were drafted and
the strongest revised once; see `CANDIDATES.md` for the full list and the
pick rationale.

## Run it

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`
when the variable is unset), reads it back, and asserts it matches exactly,
contains no newline, and is at most 140 characters.
