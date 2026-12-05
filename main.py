"""SHIFT CHANGE - the tower that forgets its floors every night.

Writes the four-line game pitch to MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). Stdlib only, deterministic,
and the output is byte-identical on every run.
"""

import os

ENTRY = """Name: SHIFT CHANGE — the tower that forgets its floors every night.
Hook: You're the night elevator operator in a 100-floor tower where every floor's layout, tenants, and hazards reshuffle at midnight, so no two shifts ever play the same.
Core loop: In the first 30 seconds you pick up a passenger, read their floor request, and choose the fastest safe route — dodging stuck doors, power cuts, and impatient tenants before the bell rings.
Why replay: Each run deals a new tower seed — new floor order, new passenger quirks, new breakdowns — plus a daily "cursed floor" modifier and a best-shift leaderboard that rewards riskier express routes.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
