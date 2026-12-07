![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)
![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sjl2003/solana-formula-01/rank.svg)
![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sjl2003/solana-formula-01/reward.svg)

# The Daily Solana Research Formula

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on make.fun.

The program prints the entry:

> DAILY SOLANA RESEARCH LOOP - runs 08:00 UTC, repeats every 4 hours:
> 1. PRICE: pull SOL and top-20 SPL closes from CoinGecko and Birdeye. Flag any move over +/-5% in 4h or +/-10% in 24h.
> 2. ON-CHAIN: query Helius for new-token mints, top-holder changes over 2%, and DEX volume spikes over 3x the 7-day median on Raydium and Orca.
> 3. SENTIMENT: scan X and Discord for the tickers flagged in steps 1-2. Count mentions, score tone, ignore single-account spikes.
> 4. SIGNAL: act only when a price flag AND an on-chain flag agree on the same ticker. One flag alone is noise.
> 5. ALERT: send one Telegram digest per signal, dedupe by (ticker, signal) for 24h, never repeat an alert. Log every alert with its source numbers.
> QUIET SUNDAY RULE: no flags, no alerts - the loop still logs a heartbeat line, so silence is data, not a crash.

Run it with `python3 main.py`. Deterministic, no network.
