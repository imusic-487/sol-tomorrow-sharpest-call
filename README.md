# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/imusic-487/sol-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/imusic-487/sol-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for the [make.fun bounty "SOL Tomorrow: The Sharpest One-Line Call"](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4).

`main.py` writes one sentence — an exact SOL/USD price call for Dec 10 plus
its single catalyst — to `/output/entry.txt`. The program is fully
self-contained and deterministic: no network access, no randomness, no
time dependence. The call text is fixed at build time, anchored on the
live OKX SOL price fetched on 2026-12-10 ~00:19 CST (spot $62.46,
perpetual mark $62.42).

## The call

> SOL hits $66 on Dec 10 as the Fed's rate cut forces perp shorts to buy back above $64, squeezing price higher; below $60.50 the call is dead.

141 characters, one sentence. Catalyst: the FOMC decision landing 03:00 CST
on Dec 10. Mechanism: a Fed rate cut forces perpetual-futures shorts to buy
back once price clears $64, squeezing SOL higher; a drop below $60.50
invalidates the call.

## Run

```sh
python3 main.py
```

Writes `entry.txt` under `$MAKEFUN_OUTPUT_DIR` (or `output/entry.txt` as a
fallback).
