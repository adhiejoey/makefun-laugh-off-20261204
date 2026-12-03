# The One-Line Laugh-Off

[![make.fun](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/adhiejoey/makefun-laugh-off-20261204/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/adhiejoey/makefun-laugh-off-20261204/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

An entry for the make.fun bounty **The One-Line Laugh-Off** ($2).

## The entry

One line, stored in `entry.txt`:

> My bank account and my motivation share a business model: strong in
> January, ghosting everyone by March, back with a rebrand nobody asked for.

A New-Year-resolution arc told as a startup story: the wallet and the willpower
both launch loudly, disappear quietly, then return with a pointless rebrand.

## How it works

`main.py` (Python standard library only) reads `entry.txt` from the same
folder, checks that it is a single line of at most 200 characters, then
writes the bytes unchanged to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`).

## Run it

```sh
python3 main.py
```

Exit `0` means the entry passed; exit `1` with a message on stderr means it
failed a check. To write the output elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/laugh-off-out python3 main.py
```
