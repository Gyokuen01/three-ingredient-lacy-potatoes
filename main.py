#!/usr/bin/env python3
"""Write the one-line recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Crush boiled baby potatoes flat, steam-dry 5 minutes, roast at "
    "220°C in foaming butter till edges lace, shower parmesan: "
    "duck-fat crisp, molten middles."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
