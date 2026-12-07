"""Christmas Day Bitcoin Call v2 - make.fun program/v1 entrypoint.

Writes one short Bitcoin outlook (1-800 UTF-8 chars) to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.
"""

import os

# Entry contract: the forecast must state one point call, one range and one
# confidence figure, so a truncated or mistyped ENTRY fails loudly instead
# of silently submitting an incomplete call.
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 800
REQUIRED_CALL = "Christmas Day 2026: $43,000"
REQUIRED_RANGE = "range $38,000-$50,000"
REQUIRED_CONFIDENCE = "64% confidence"

ENTRY = (
    "The bounce is the tell. Bitcoin crashed to $40,953 on 5 Dec, its lowest "
    "since January 2024, on the AI-encryption scare, then snapped back 17% to "
    "about $48,200 on 7 Dec with no institutional buying: spot ETFs lost "
    "$1.38bn in December's first four sessions, $949m of it from BlackRock's "
    "IBIT in two days, after a record $6.2bn November, and no ETF session has "
    "run since. A rally with no flows is short-covering, not a reversal. The "
    "Fed meets 8-9 Dec with a 25bp hike priced near 95%, to 4.00-4.25% with "
    "Bitcoin down 47% year to date. Holiday liquidity is thin, so the next "
    "outflow wave moves price more, not less. Expect a retest of the lows. "
    "Christmas Day 2026: $43,000, range $38,000-$50,000, 64% confidence. "
    "Wrong if the Fed holds on 9 Dec or ETF inflows exceed $300m on two "
    "straight days."
)


def validate_entry(text):
    """Check the entry against the contract before writing it out."""
    if not (MIN_ENTRY_LEN <= len(text) <= MAX_ENTRY_LEN):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_ENTRY_LEN, MAX_ENTRY_LEN, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for required in (REQUIRED_CALL, REQUIRED_RANGE, REQUIRED_CONFIDENCE):
        if required not in text:
            raise ValueError("entry is missing required element: %r" % required)


def main():
    text = ENTRY
    validate_entry(text)
    encoded = text.encode("utf-8")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(encoded)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
