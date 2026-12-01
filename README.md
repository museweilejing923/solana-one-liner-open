# solana-one-liner-open

[![make.fun · u-hamsyh-the-solana-one-liner-open-d06f1b73](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/museweilejing923/solana-one-liner-open/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/museweilejing923/solana-one-liner-open/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)

The entry:

> Solana is the internet's express lane: send money, art, or game items worldwide in seconds for less than a cent, no bank required.

130 characters, limit 200.

The line pitches the network itself to someone who has never used it, not a coin, a price, or a return. "The internet's express lane" gives a newcomer an instant mental picture, and the rest stays concrete: money, art, or game items, sent worldwide in seconds, for less than a cent, with no bank required. Every claim answers a beginner's first questions — what does it do, how fast, how much, who is it for — and the phrase is easy to repeat, which is what a one-liner is for.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Guard functions check the line's presence and cleanliness, that it opens with Solana and keeps its pitch phrases, that it speaks to newcomers, and that it has enough body to land; the first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `ensure_present` — not blank, at most 200 characters
- `ensure_clean` — one line, no control characters
- `ensure_solana` — opens with "Solana", keeps "seconds" and "express lane"
- `ensure_newcomer` — keeps "no bank" and "less than a cent"
- `ensure_shape` — at least 15 words, ends with a full stop
