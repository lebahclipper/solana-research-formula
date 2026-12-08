#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (gate: 1-600 chars).
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH LOOP - 07:00 UTC cron (GitHub Actions). "
    "1) PULL: CoinGecko Pro price + 24h volume, Helius webhooks on-chain "
    "(new mints, whale txs >$100k), Birdeye DEX screener, Santiment + "
    "LunarCrush sentiment. "
    "2) SCORE: GPT-4o-mini rates each item 0-10 (novelty, volume change, "
    "dev activity); keep >=7. "
    "3) ALERT: >=2 sources agree AND (SOL +/-3% or volume 2x 7-day avg) "
    "-> Telegram + Discord; else digest only. "
    "4) DEDUP: hash alert text, suppress repeats 6h, per-token cooldown 24h. "
    "5) FAIL-SAFE: timeout 3x -> retry 5 min, page on-call, log to SQLite, "
    "resume from checkpoint."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside gate 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
