# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

## The call

> ETH pushes higher tomorrow once it breaks the $1,435.75 session high, with buyers reclaiming that level on rising volume; the call is wrong if ETH trades below $1,427.66.

One sentence, 170 characters. It commits to a direction (up), names one checkable catalyst (the break of the $1,435.75 session high), and gives one exact invalidation price ($1,427.66, the live intraday low) that proves the call wrong if ETH trades below it.

## Live price at build time

ETH **$1,433.39** (Kraken last trade), fetched **2026-12-09 07:51:39 WIB**. Cross-checked: CoinGecko $1,433.72, Coinbase $1,432.57. (Binance was geo-blocked from this machine, so the public Kraken ticker was used as the primary source.) 24h range $1,405.44–$1,465.99; session high $1,435.75; intraday low $1,427.66.

## What main.py does

`main.py` writes the call above to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Before writing it validates the bounty gate: the text must be UTF-8, 1–240 characters, 1–2 sentences, and contain one exact `$` price with two decimals as the invalidation level. It writes nothing if validation fails.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/eth-tomorrow-out python3 main.py
```

## Bounty

[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) on make.fun.
