#!/usr/bin/env python3
"""Sell a Comb to a Bald Man — make.fun one-line entry.

Entry name: "Oak Comb Guarantee"
Bounty: u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da

A single dead-straight sales pitch: a solid oak comb, priced and
guaranteed, sold to the man with nothing left to comb. The joke is
the guarantee itself — it can only ever be honoured.

Running this program writes the entry line to /output/entry.txt.
"""

import os

ENTRY_LINE = (
    "Solid oak comb, $5 \u2014 guaranteed to glide through every hair "
    "you own, or your money back, no questions, no hair required."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
