#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry 1.

Writes a single sharp ETH call for the next trading day to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The call was drafted at build time from the live ETH price
(Kraken last $1,433.39 at 2026-12-09 07:51:39 WIB; 24h range
$1,405.44-$1,465.99, session high $1,435.75, intraday low $1,427.66).
It commits to one direction, names one checkable catalyst (the break
of the $1,435.75 session high) and one exact invalidation price
($1,427.66) that proves the call wrong if ETH trades below it.

Gate enforced before writing: UTF-8 text, 1-240 chars, 1-2 sentences,
contains one exact $ price with 2 decimals as the invalidation level.
"""

import os
import re
import sys

CALL = (
    "ETH pushes higher tomorrow once it breaks the $1,435.75 session high, "
    "with buyers reclaiming that level on rising volume; the call is wrong "
    "if ETH trades below $1,427.66."
)

PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})*\.\d{2}")
SENTENCE_END_RE = re.compile(r"[.!?](?=\s|$)")


def sentence_count(text: str) -> int:
    # Split on sentence-ending punctuation, ignoring the decimal point
    # inside prices like $1,435.75.
    stripped = PRICE_RE.sub("", text)
    return len([s for s in re.split(r"[.!?]+", stripped) if s.strip()])


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > 240:
        raise ValueError(f"entry is {len(text)} chars, over the 240 limit")
    prices = PRICE_RE.findall(text)
    if not prices:
        raise ValueError("entry has no exact $ price with 2 decimals")
    # The invalidation level is the price in the "call is wrong if" clause:
    # it must be present, exact, and distinct from the catalyst level.
    m = re.search(r"call is wrong if ETH trades (?:below|above) (\$\d[\d,]*\.\d{2})", text)
    if not m:
        raise ValueError("entry has no explicit invalidation clause")
    invalidation = m.group(1)
    if len(set(prices)) < 2:
        raise ValueError("catalyst and invalidation prices must differ")
    if invalidation not in prices:
        raise ValueError("invalidation price not found among entry prices")
    n = sentence_count(text)
    if not 1 <= n <= 2:
        raise ValueError(f"entry has {n} sentences, must be 1-2")


def main() -> int:
    validate(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {path} ({len(CALL)} chars, {sentence_count(CALL)} sentence)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
