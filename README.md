# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/competitions/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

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

Run it:

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

The output is a single line of UTF-8 text, well under the 200-character
limit, and identical on every run.
