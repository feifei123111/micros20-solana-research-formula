# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/feifei123111/micros20-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/feifei123111/micros20-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A small program for the [make.fun](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty "The Daily Solana Research Formula".

`main.py` writes a practical AI workflow formula to `/output/entry.txt`
that automates daily Solana market research and alerting: it names the
data it reads (CoinGecko, Coinglass, DefiLlama, Solana Beach), sets the
order the daily checks run in, states the real thresholds that separate
noise from something worth acting on, and shows how alerts are raised,
routed to Telegram, and kept from repeating — with rules that hold up on
a quiet Sunday as well as a violent one.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
