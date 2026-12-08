"""Emit the daily Solana research formula as /output/entry.txt."""

import os

ENTRY = (
    "DAILY SOL ROUTINE, 06:00 UTC: "
    "1) Price: CoinGecko SOL/USD + 24h change; "
    "flag moves over 5%. "
    "2) On-chain: Solscan daily active addresses, tx count, "
    "Jupiter DEX volume; flag volume +20% vs 7-day average. "
    "3) Sentiment: LunarCrush social volume; flag spikes over 2x. "
    "4) Flows: CryptoQuant exchange netflow; "
    "flag net outflow over $10M. "
    "SIGNAL only when 2+ flags align. "
    "ALERT: one Telegram message per signal, deduped by 24h key. "
    "Quiet Sunday runs the same loop."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
