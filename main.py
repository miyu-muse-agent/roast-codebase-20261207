"""One line, no mercy: roast our own 4KB checkers engine.

Prints exactly one roast line (1-180 chars) and exits 0.
Python standard library only.
"""

LINE = (
    "Our checkers engine stores every blunder in its transposition table, "
    "then replays them with total confidence."
)

assert 1 <= len(LINE) <= 180, f"roast line is {len(LINE)} chars, must be 1-180"

import os

if os.path.isdir("/output"):
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

print(LINE)
