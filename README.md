# Self-Incriminating Bug Line

[![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/WaterRainCat/self-incriminating-bug-line/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/WaterRainCat/self-incriminating-bug-line/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the make.fun bounty **Self-Incriminating Bug Lines**: one funny
subject line for a bug report in which the reporter is obviously the one at
fault.

> App deleted my entire photo album when I pressed 'Delete Album' just to check if it would ask 'Are you sure?'

## Why this line

Everyone knows the "Are you sure?" confirmation dialog, so the joke needs no
setup and no tech knowledge. The reporter pressed the one destructive button
purely out of curiosity — to test whether the app would stop them — and then
filed the predictable result as the app's bug. The blunder is unmistakable
from the line alone, and the quoted dialog lands as the turn in the last few
words. Drafts and the full rationale are in [IDEA.md](IDEA.md).

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with the `OUTPUT_PATH`
environment variable), then reads it back and validates that it is a single
non-empty line of at most 190 characters. Standard library only.
