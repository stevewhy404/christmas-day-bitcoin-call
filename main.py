"""Christmas Day Bitcoin Call — deterministic entry writer.

Writes a tight Bitcoin outlook ending in one Christmas Day 2026 price
call to /output/entry.txt (gate: UTF-8, 1-800 chars).
"""

import os

ENTRY = (
    "Bitcoin fell ~17% to $42,200 in early December after quantum-computing "
    "headlines, triggering $3.91B of liquidations, then bounced to $44,800 "
    "as forced sellers were flushed. Spot ETF flows are the swing factor: "
    "November ended with net outflows, but exchange balances at "
    "multi-year lows, so renewed inflows would tighten supply fast. The "
    "April 2024 halving cut issuance to 450 BTC/day while long-term holders "
    "accumulate. Funding rates reset to neutral and open interest "
    "fell with the flush instead of rebuilding, so the next leg is "
    "spot-driven, not leverage. Macro is the wildcard - a dovish Fed into "
    "year-end supports risk. Call: BTC $52,000 on "
    "Christmas Day 2026, range $46,000-$58,000, 60% confidence. Wrong if "
    "ETF flows stay negative into mid-December or a quantum break "
    "is demonstrated."
)


def main() -> None:
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
