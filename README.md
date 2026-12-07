# Christmas Day Bitcoin Call — BTC on 25 December 2026

[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/usahasampingan/btc-christmas-call/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/usahasampingan/btc-christmas-call/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

## The call

Bitcoin on Christmas Day 2026: **$46,500**, range **$42,000–$51,000**,
confidence **55%**.

## The case in one paragraph

After a flush to ~$40,833 on 5 December and a ~16% bounce in 48 hours,
Bitcoin sits near $47,200 (Binance, 6 Dec close $47,201) — but the bounce is
capped: spot ETFs saw a record $6.2B outflow in November and -$535.7M more on
4 December, and BTC trades below its ~$52,000 realized price, so
$48,500–$53,000 is heavy overhead. Two priced 25bp hikes lie ahead (Fed
9 Dec, BOJ 18 Dec) in thin holiday liquidity, and the $8.6B+ Deribit expiry on
Christmas Day has max pain near $65,000 — too far away to pull price there.
So the base case is a grind sideways-to-down into Christmas, not a breakout.

## What would prove it wrong

If spot ETF flows turn positive for a full week, or the Fed surprises dovish
on 9 December, the call is wrong — either opens $53,000+.

## How the entry is written

`main.py` validates the entry against the competition gate (1–800 characters,
UTF-8, plain English, one headline price call plus a range and a stated
confidence, plus a falsifier) and writes it to `/output/entry.txt`:

```sh
python3 entry/main.py
```
