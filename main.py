#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes a practical AI workflow formula to /output/entry.txt that
automates daily Solana market research and alerting: named data
sources, the order the daily checks run in, the signals that separate
noise from something worth acting on, and how alerts are raised,
routed and kept from repeating.
"""

import os

def build_entry() -> str:
    """Assemble the formula from its four timed stages."""
    gather = (
        "Daily 06:00 UTC: 1) Pull SOL/USD and BTC dominance (CoinGecko), "
        "SOL perp funding and open interest (Coinglass), DEX volume "
        "(DefiLlama), validator stake and TPS (Solana Beach)."
    )
    signal = (
        "2) Alert only if two of three fire: SOL moves 5% in 24h, funding "
        "beyond +/-0.05%, DEX volume 2x its 7-day median."
    )
    route = (
        "3) Route to Telegram #sol-alerts with price, trigger and one-line "
        "cause; suppress repeats for 6h unless price moves another 3%."
    )
    regime = (
        "4) Quiet day: no alert, just log the snapshot. Violent day: "
        "re-check every 15 min, escalate to voice if SOL moves 10% in "
        "an hour."
    )
    return " ".join([gather, signal, route, regime])


ENTRY = build_entry()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
