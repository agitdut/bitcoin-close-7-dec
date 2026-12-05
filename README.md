# bitcoin-close-7-dec

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/agitdut/bitcoin-close-7-dec/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/agitdut/bitcoin-close-7-dec/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One exact Bitcoin price call and one sentence of reasoning for the Binance BTC/USDT daily close on 7 December 2026.

**The call: BTC $45,487.** After a four-day crash from ~$59,954 to a $40,843 capitulation wick (2 Dec NSA/CISA post-quantum warning, $3.79B liquidations in 24h), the relief bounce retests the $45,500 breakdown level from the 4 December close ($45,499.68) — and stalls just under it.

`main.py` (Python 3 stdlib only, no network, no randomness) ships the researched market snapshot and writes the call deterministically to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt`. For a local check, pass an explicit path:

```sh
python3 main.py /tmp/entry.txt
./verify.sh
```
