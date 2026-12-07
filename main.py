"""Christmas Day Bitcoin Call — writes the forecast to /output/entry.txt.

Deterministic, standard library only, no network access. The entry text is
a fixed string: a tight English Bitcoin outlook ending with one concrete
Christmas Day 2026 price call, a range and a stated confidence.
"""

import os

ENTRY = (
    "Bitcoin trades near $46,900 on 7 December, up 7-8% in 24 hours after a "
    "flush to about $42,000 on 4 December, but still down 22% on the week "
    "and 47% year to date. Closes $43,079 (5 Dec) and $47,201 (6 Dec). "
    "24-hour volume about $46bn, market cap $940bn; 20.12m of 21m coins "
    "mined. A capitulation bounce, not a trend change: the week still reads "
    "as a broken market. Into Christmas, what matters is spot ETF flows, "
    "funding rates and macro liquidity; the halving's supply squeeze helps "
    "only if demand returns. Assumption: no new forced selling and ETF "
    "demand stabilises. Wrong if ETFs post three straight days of net "
    "outflows or a daily close below $42,000 - then $38,000 is next. "
    "Christmas Day call: $49,000. Range $44,000-$54,000. Confidence 55%."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
