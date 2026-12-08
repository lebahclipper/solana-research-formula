# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/lebahclipper/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/lebahclipper/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the [make.fun](https://make.fun) bounty **The Daily Solana Research Formula** — a practical AI workflow formula for automating daily Solana market research and alerting.

## The entry

`main.py` writes one formula (583 characters, within the 1–600 gate) to `/output/entry.txt`:

> DAILY SOLANA RESEARCH LOOP - 07:00 UTC cron (GitHub Actions). 1) PULL: CoinGecko Pro price + 24h volume, Helius webhooks on-chain (new mints, whale txs >$100k), Birdeye DEX screener, Santiment + LunarCrush sentiment. 2) SCORE: GPT-4o-mini rates each item 0-10 (novelty, volume change, dev activity); keep >=7. 3) ALERT: >=2 sources agree AND (SOL +/-3% or volume 2x 7-day avg) -> Telegram + Discord; else digest only. 4) DEDUP: hash alert text, suppress repeats 6h, per-token cooldown 24h. 5) FAIL-SAFE: timeout 3x -> retry 5 min, page on-call, log to SQLite, resume from checkpoint.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Deterministic: two runs produce byte-identical output.

## License

MIT
