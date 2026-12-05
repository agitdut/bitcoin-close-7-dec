#!/usr/bin/env python3
"""Bitcoin closing price call for 7 December 2026 (Binance BTC/USDT daily close).

Deterministic: the call is fixed at build time from the market snapshot below.
No network access, no randomness, no environment input. Two runs produce
byte-identical output.

Market snapshot (researched 5 Dec 2026 ~20:45 UTC, Binance US public API
plus news coverage of the sell-off):
  - BTC/USDT ~$43,200 after a four-day crash from ~$59,954 (30 Nov close).
  - 3 Dec: close $52,857.92 after an intraday low of $50,854.82.
  - 4 Dec: close $45,499.68 after an intraday low of $41,500.79.
  - 5 Dec (in progress): low $40,842.81, high $45,900.00, heavy volume.
  - Trigger: 2 Dec NSA/CISA/White House warning urging a faster shift to
    post-quantum cryptography; $3.79B of liquidations in 24h and a record
    ~$4B capitulation day (Glassnode, 4 Dec).
  - CryptoQuant bottom band: $42,400-$45,050 (15-20% below realized price).

The call: the capitulation wick to $40,843 flushed leveraged longs, and the
relief bounce retests the breakdown level — the 4 December close at
$45,499.68, i.e. the $45,500 level. The close for 7 December is set just
under that level, at $45,487, because a retest that stalls a hair below the
broken level is the classic failed-reclaim shape after a flush.
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $45,487. "
    "The relief bounce retests the 45,500 breakdown level from the "
    "4 December close after the 40,843 capitulation wick flushed "
    "3.79 billion dollars in liquidations."
)


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"entry length {len(text)} outside 1-240")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    # Exactly one price call: a single "$<digits>" token, no range, no
    # second guess, no hedge words ("roughly", "around") anywhere.
    if text.count("$") != 1:
        raise SystemExit("entry must contain exactly one price")
    for hedge in ("roughly", "around", "approximately", "~"):
        if hedge in text.lower():
            raise SystemExit(f"entry contains hedge word: {hedge}")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
