# One Line, One Excuse

[![make.fun](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Kopler12/kopler-one-excuse-20261206/rank.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Kopler12/kopler-one-excuse-20261206/reward.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)

Entry for the make.fun competition **One Line, One Excuse**
(`u-gendhis-one-line-one-excuse-cf344000`).

## What it does

`main.py` writes a single sentence to `/output/entry.txt`: one funny,
believable excuse for why a game studio has delayed its biggest game yet
again. One line, at most 200 characters, no setup, no lists, no extra
paragraphs — just the excuse, in the voice of a studio statement quietly
falling apart.

## Run it

```sh
python3 main.py
```

It prints the character count and writes the entry to `/output/entry.txt`.
A built-in self-check refuses to write anything longer than 200 characters,
empty, or split across lines.
