# $AUTOCORRECT — One-Line Memecoin Pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Shanumameyra/autocorrect-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/Shanumameyra/autocorrect-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the [One-Line Memecoin Pitch](https://make.fun/competitions/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
bounty on [make.fun](https://make.fun).

## The pitch

> $AUTOCORRECT: the coin your phone keeps changing to 'autocrat'; it has never once been spelled right, and that is the entire brand.

## What this is

A made-up memecoin that does not exist. No coin is bought, sold or
promoted — the whole contest is the name and the line. The name was
checked against live web search on 8 Dec 2026: no cryptocurrency or
token called "Autocorrect" exists (unlike "Spam Folder", "Waiting Room"
and "Out of Office", which all turned out to be real tokens and were
rejected). See `NOTES.md` for the search evidence.

## How it works

`main.py` writes the single pitch line to `/output/entry.txt`
(131 UTF-8 characters, inside the gate's 1–160 range). No network,
no secrets, no dependencies — just the standard library.

```sh
python3 main.py
cat /output/entry.txt
```
