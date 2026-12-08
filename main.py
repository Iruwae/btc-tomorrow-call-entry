#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one coherent thesis: direction, single key
catalyst, exact invalidation price) to /output/entry.txt.
Python 3 stdlib only, no network.
"""

import os

ENTRY = (
    "Bitcoin breaks down to $45,000 tomorrow as the Fed delivers its "
    "near-certain 25bp hike to 4.25% and Powell's dots signal more "
    "tightening, draining the quantum-relief bounce. "
    "The call is dead if BTC reclaims $48,767."
)


def main():
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
