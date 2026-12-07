#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a tight Bitcoin outlook ending in one Christmas Day (25 Dec 2026)
price call to /output/entry.txt and self-validates the competition gate.
Stdlib only, no network.
"""

import os
import re
import sys

ENTRY = (
    "Bitcoin trades near $47,200 (Binance; 6 Dec close $47,201) after a flush "
    "to ~$40,833 on 5 Dec and a ~16% bounce in 48 hours as $4-7B of leveraged "
    "positions were liquidated, funding stayed positive, and AI-quantum panic "
    "faded. The bounce is capped: spot ETFs saw a record $6.2B November "
    "outflow, plus -$535.7M on 4 Dec, and BTC sits below its ~$52,000 realized "
    "price, capping rallies at $48,500-$53,000. Two priced 25bp hikes (Fed "
    "9 Dec, BOJ 18 Dec) loom into thin holiday liquidity; the $8.6B+ Christmas "
    "Day Deribit expiry has max pain near $65,000, too far to matter. Call, if "
    "outflows persist and hikes land priced: $46,500 on 25 Dec, range "
    "$42,000-$51,000, confidence 55%. Wrong if ETF flows turn positive for a "
    "week or the Fed surprises dovish on 9 Dec; either opens $53,000+."
)


def validate(text):
    errors = []
    if not 1 <= len(text) <= 800:
        errors.append(f"length {len(text)} not in 1-800")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        errors.append("entry is not plain ASCII (gate expects English text)")
    if not re.search(r"Call[,:]", text):
        errors.append("no headline price call")
    if not re.search(r"range \$\d[\d,]*-\$\d[\d,]*", text):
        errors.append("no price range")
    if not re.search(r"confidence \d+%", text):
        errors.append("no stated confidence")
    if "Wrong if" not in text:
        errors.append("no falsifier (what would prove the call wrong)")
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for e in errors:
            print(f"GATE FAIL: {e}", file=sys.stderr)
        return 1
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
