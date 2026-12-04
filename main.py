#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow -- entry writer.

Writes the Dec 6 close forecast to /output/entry.txt.
Deterministic, stdlib only, no network, no wall clock.

The entry is assembled from named parts so each claim stays checkable:
the call, the two $50k holds, the faded bounce, the realized-price level,
the flows, and the two-sided risk.
"""

import os

OUT_PATH = "/output/entry.txt"

# Forecast for the Dec 6 close (entries close Dec 5 14:20 UTC).
# Prices verified 2026-12-04: BTC ~$52,300; Dec 3 low $50,855, close
# $52,853; Dec 4 low $50,100, intraday high $55,060; realized price
# ~$52,800; 123.6% Fib $47,514; resistance $54,000.
CALL = "$51,600 on Dec 6"
HOLDS = "$50k held twice ($50,855 Dec 3, $50,100 Dec 4)"
BOUNCE = "but the $55,060 bounce faded to $52,300"
LEVELS = "BTC is under its $52,800 realized price, futures lean short"
WEEKEND = "and thin weekend trade follows the slide"
RISK = "Break $50k and $47,514 is next; dovish jobs cap it at $54,000."


def build_entry() -> str:
    """Assemble the entry text from its named parts."""
    return (
        f"{CALL}: {HOLDS}, {BOUNCE}. "
        f"{LEVELS}, {WEEKEND}. "
        f"{RISK}"
    )


def validate_entry(text: str) -> None:
    """Gate: UTF-8 text, 1-280 chars, not whitespace-only."""
    if not text or text.isspace():
        raise SystemExit("entry is empty or whitespace-only")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    text.encode("utf-8")


def write_entry(text: str) -> None:
    """Write the entry, then re-read and verify it byte-identical."""
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise SystemExit("re-read mismatch: output differs from entry")


def main() -> None:
    text = build_entry()
    validate_entry(text)
    write_entry(text)
    print(f"wrote {OUT_PATH}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
