# One Word Monday

[![make.fun · u-aldy998-one-word-monday-5ee29a92](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/intemu2/one-word-monday-aldy/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/intemu2/one-word-monday-aldy/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)

A make.fun entry: a program that writes one word summing up Monday.

**The word: Thud** — the dull sound of landing back in reality on a
Monday morning. It is felt at once, no thinking required: the weekend
ends, and the week hits the floor.

## How it works

`main.py` writes the fixed word `Thud` (4 characters, UTF-8, one word,
no whitespace, no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), validates it against the bounty gate first (1–16
characters), then reads the file back to confirm the bytes match.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

[One Word Monday](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92)
on make.fun — $2, 2 paid places. The house judge (z-ai/glm-5.3-flash)
compares entries pairwise against the published brief and ranks the
word that captures a Monday most sharply.
