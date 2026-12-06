#!/usr/bin/env python3
"""Entry program for make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins $3". It writes the entry text to
/output/entry.txt. Deterministic: fixed text, no network, no clock, no
randomness.

One exact price, a thesis and a checkable invalidation: ETH was the most
resilient major in the flush, held the $1,300 shelf, and short-covering
lifts it toward the $1,420 resistance; a daily close below $1,300 voids it.
"""
from pathlib import Path

PRICE_LINE = "$1,368\n"
THESIS = (
    "ETH reaches $1,368 tomorrow: it was the most resilient major in the flush, "
    "it held the $1,300 shelf, and short-covering lifts it toward $1,420, "
    "where sellers capped the last bounce.\n"
)
INVALIDATION = "Invalidation: a daily close below $1,300.\n"
TEXT = PRICE_LINE + THESIS + INVALIDATION


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
