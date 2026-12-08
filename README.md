# $AUTOCORRECT — One-Line Memecoin Pitch

[![make.fun bounty](https://img.shields.io/badge/make.fun-One--Line%20Memecoin%20Pitch-blue)](https://make.fun/competitions/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![make.fun reward](https://img.shields.io/badge/reward-%242-brightgreen)](https://make.fun/competitions/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![make.fun entry](https://img.shields.io/badge/entry-autocorrect--memecoin--pitch-orange)](https://make.fun/competitions/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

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
