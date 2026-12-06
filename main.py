#!/usr/bin/env python3
"""ETH Tomorrow: sharpest price call — writes the forecast to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Call: on Monday Dec 7, ETH ranges $1,380-$1,460 and closes above $1,412, reclaiming "
    "Friday's close. Thesis: the weekend flush is done - $312M liquidated (77% longs), "
    "open interest fell 7.3% and funding sits near zero, so no crowded long remains to "
    "squeeze. Monday restores the marginal buyer: after $225M of Thu-Fri ETF outflows, "
    "even flat ETF flows end forced selling, and ETH/BTC holding 0.030 on post-quantum "
    "rotation means ETH leads any BTC stabilization. Invalidation: a 4-hour close below "
    "$1,312; a break of $1,243 kills the bounce entirely."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
