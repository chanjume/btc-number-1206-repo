#!/usr/bin/env python3
"""Call the Bitcoin number: write one price call + one reason to /output/entry.txt.

Stdlib only, no network. The entry is a single fixed text: a definite BTC
price for 00:00 UTC 8 December 2026 plus one sentence of causal reasoning.
"""
import os

ENTRY = (
    # Price call for 00:00 UTC 8 December 2026; reason names the checkable
    # drivers: the $40,000 put wall, RSI 15, and 24h liquidations of $677M.
    "$42,300 at 00:00 UTC 8 December 2026, because the $40,000 put wall "
    "absorbs the quantum-rumor flush while an RSI of 15 and liquidations "
    "shrunk to $677M slow the selling into the weekly close."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
