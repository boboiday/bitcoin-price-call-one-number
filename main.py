#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

Stdlib only, no network, no randomness, fully deterministic.
"""

import os

FORECAST = (
    "BTC/USD $50,900 at 21:00 WIB, 5 Dec 2026. The $60,139 to $51,289 "
    "dump left lower highs, the $53,677 bounce faded fast, and price is "
    "grinding at the lows with sellers in control into the weekend, so "
    "momentum points to a fresh leg down. A reclaim of $53,700 changes "
    "the call."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the sealed gate: entry must be 1-280 characters.
    assert 1 <= len(FORECAST) <= 280, len(FORECAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
