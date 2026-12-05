#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Entrypoint for the make.fun bounty
u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.

The program writes one short ETH forecast for tomorrow (6 December 2026)
to /output/entry.txt: one concrete price call, one causal thesis, and one
checkable invalidation level. The text is fixed and deterministic -- the
call was formed from the live ETH price checked at build time
(~$1,325 on 5 December 2026, ~19:00 UTC) and the day's market facts
($3.76B liquidated on 4 December, ETH at its lowest since January 2023,
$155M of spot-ETF outflows on 3 December). No network, no randomness,
no clock: both grader runs write the same bytes.

Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters,
not only whitespace.
"""

import os
import sys

# The forecast. One view, argued at full strength: a bounce, not a
# continuation of the flush.
ENTRY_TEXT = (
    "CALL: ETH trades to $1,450 on Dec 6, up from ~$1,325. "
    "THESIS: Dec 4-5 was forced selling, not repricing -- $3.76B liquidated "
    "in a day, ETH hit its lowest since Jan 2023 near $1,240, and spot ETFs "
    "lost $155M. A liquidation cascade exhausts sellers: the leveraged longs "
    "are gone, so nobody is left to sell, while the $1,300 round number "
    "draws dip buyers and crowded shorts must buy back to cover. That "
    "short-covering plus new bids carries ETH through the $1,414 Dec 4 "
    "close to $1,450. "
    "INVALIDATION: an hourly close below $1,260 (today's low) -- fresh "
    "selling, not a flush, and the call is wrong."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 600


def check_gate(text: str) -> str | None:
    """Return an error message if `text` fails the sealed gate, else None."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return f"entry is {len(text)} chars, outside 1-600"
    if not text.strip():
        return "entry is only whitespace"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not encodable as UTF-8: {exc}"
    for marker in ("$1,450", "INVALIDATION", "$1,260"):
        if marker not in text:
            return f"entry is missing required marker {marker!r}"
    return None


def main() -> int:
    text = ENTRY_TEXT.strip()

    error = check_gate(text)
    if error is not None:
        print(f"gate check failed: {error}", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # Round-trip: the file on disk must be byte-identical to what we meant
    # to write, so both grader runs produce the same artifact.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != text:
        print("written file does not match entry text", file=sys.stderr)
        return 1
    if check_gate(written) is not None:
        print("written file fails the gate", file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT_PATH} ({len(text)} chars, gate OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
