# Where the GPS Finally Gives Up

[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Kopler12/kopler-gps-gives-up/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Kopler12/kopler-gps-gives-up/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

The one line a navigation device says out loud at the moment it finally gives
up on you — in its own flat, faintly passive-aggressive voice, after watching
you ignore its last nine turns. It doesn't recalculate, it doesn't plead, it
just stops helping and stays to watch.

## How it works

`main.py` is a small self-contained Python program with no network access and
no files read from outside the repository. It holds the entry line as a
constant and writes it (plus a trailing newline) to `entry.txt` inside the
output directory: `/output` by default, or `$OUTPUT_DIR` when that
environment variable is set, so the entry can be tested locally. Before
writing, it validates the line — non-empty, a single line, at most 200
characters — and exits with an error instead of producing an invalid entry.
The output is deterministic: the same single line of UTF-8 text, well under
the 200-character limit, on every run.

## How to run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

## The entry

> "Fine. You ignored my last nine turns. From here on, I'm just watching you get lost."

## Bounty

This entry was built for the make.fun bounty
[Where the GPS Finally Gives Up](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62).
