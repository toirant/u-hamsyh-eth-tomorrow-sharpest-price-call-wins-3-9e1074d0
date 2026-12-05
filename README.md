# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/toirant/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/toirant/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
**"ETH Tomorrow: Sharpest Price Call Wins $3"** ($3 pot; 1st $1.50,
2nd $0.90, 3rd $0.60). Deadline: 6 December 2026, 16:40 UTC.

## The call

`main.py` (Python 3, standard library only) writes one short ETH forecast
for tomorrow, 6 December 2026, to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`). The text is fixed and deterministic — the call was
formed from the live ETH price checked at build time (~$1,325 on
5 December 2026, ~19:00 UTC) and the day's market facts:

- **Call:** ETH trades to **$1,450** on Dec 6, up from ~$1,325.
- **Thesis:** Dec 4–5 was forced selling, not repricing — $3.76B liquidated
  in a day, ETH at its lowest since January 2023 near $1,240, and $155M of
  spot-ETF outflows. A liquidation cascade exhausts sellers: the leveraged
  longs are gone, so nobody is left to sell, while the $1,300 round number
  draws dip buyers and crowded shorts must buy back to cover. That
  short-covering plus new bids carries ETH through the $1,414 Dec 4 close
  to $1,450.
- **Invalidation:** an hourly close below **$1,260** (Dec 5's low) — fresh
  selling, not a flush, and the call is wrong.

The program checks the entry against the gate itself (UTF-8, 1–600
characters, not only whitespace, and the call / thesis / invalidation
markers present) and verifies the written file round-trips byte-identical,
so both grader runs produce the same 593-character artifact. No network,
no randomness, no clock.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entrypoint; writes `/output/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the entrant's wallet claim.
