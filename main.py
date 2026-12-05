"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Market anchors (5 Dec 2026, checked before writing):
- BTC crashed to an intraday low near $42,000 on 4 Dec 2026, its lowest
  since February 2024, then bounced back toward ~$45,000.
- $3.62 billion liquidated in 24 hours — a forced-seller flush.
- Triggers: quantum-security fears plus a record $715.6M ETF outflow
  on 3 Dec 2026.
- BTC fell below its realized price of ~$52,500.
- Analysts: if $42,000 breaks, the next stops are $40,000 / $39,400.

The call: after a liquidation flush of this size, forced selling is
largely exhausted, so a retest of the $42,000 low holds and the bounce
extends toward $50,000 within 48 hours. Pure stdlib, no network, no
clock, no randomness — the output is fully deterministic.

Validation: the entry is checked before writing — length within
MIN_CHARS..MAX_CHARS (expected 125 characters), exactly one line,
and no leading or trailing whitespace.
"""

import os

# Market anchors, 4-5 Dec 2026.
INTRADAY_LOW_USD = 42_000
BOUNCE_LEVEL_USD = 45_000
TARGET_USD = 50_000
LIQUIDATIONS_24H_USD_B = 3.62
TIMEFRAME_HOURS = 48

# Bounty entry limits: a single line, 1-160 characters.
MIN_CHARS = 1
MAX_CHARS = 160

ENTRY = (
    "Bitcoin retests $42,000 within 48 hours, then bounces toward "
    "$50,000 as the $3.62B liquidation flush exhausts forced sellers."
)


def build_entry():
    """Return the single-line Bitcoin price call."""
    return ENTRY


def validate_entry(entry):
    """Check the entry is one clean line within the length limits."""
    assert MIN_CHARS <= len(entry) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(entry)}"
    )
    assert "\n" not in entry and "\r" not in entry, (
        "entry must be a single line"
    )
    assert entry == entry.strip(), (
        "entry must not start or end with whitespace"
    )
    return entry


def main():
    entry = validate_entry(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
