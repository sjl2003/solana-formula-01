#!/usr/bin/env python3
"""make.fun entry: The Daily Solana Research Formula — prints the formula."""
FORMULA = 'DAILY SOLANA RESEARCH LOOP - runs 08:00 UTC, repeats every 4 hours:\n1. PRICE: pull SOL and top-20 SPL closes from CoinGecko and Birdeye. Flag any move over +/-5% in 4h or +/-10% in 24h.\n2. ON-CHAIN: query Helius for new-token mints, top-holder changes over 2%, and DEX volume spikes over 3x the 7-day median on Raydium and Orca.\n3. SENTIMENT: scan X and Discord for the tickers flagged in steps 1-2. Count mentions, score tone, ignore single-account spikes.\n4. SIGNAL: act only when a price flag AND an on-chain flag agree on the same ticker. One flag alone is noise.\n5. ALERT: send one Telegram digest per signal, dedupe by (ticker, signal) for 24h, never repeat an alert. Log every alert with its source numbers.\nQUIET SUNDAY RULE: no flags, no alerts - the loop still logs a heartbeat line, so silence is data, not a crash.'


def main():
    print(FORMULA)


if __name__ == "__main__":
    main()
