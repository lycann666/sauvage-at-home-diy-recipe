#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes the winning DIY perfume recipe (pairwise winner #12, gate 24/25)
to /output/entry.txt. The recipe text is written exactly as authored;
this program only carries it to the harness output path.
"""

import argparse
import os
import sys

RECIPE = (
    "Sauvage at Home \u2014 EDP 20% (100 ml)\n"
    "Base: ambroxan 0.8 g + vanilla absolute 1.2 ml. "
    "Heart: lavender EO 1.6 ml, Sichuan pepper EO 0.6 ml, "
    "star anise EO 0.4 ml. "
    "Top: Calabrian bergamot EO 2.4 ml. "
    "Perfumer's alcohol 95% to 100 ml.\n"
    "1) Dissolve ambroxan in 20 ml warm alcohol. "
    "2) Stir in vanilla, rest 10 min. "
    "3) Add heart oils, then bergamot last. "
    "4) Top up alcohol, shake 2 min. "
    "5) Macerate 4 weeks in a dark amber bottle, cool place; "
    "shake daily week 1. "
    "6) Filter through coffee filter, rest 48 h.\n"
    "Patch-test a diluted drop on inner arm 24 h before wearing. "
    "Alcohol is flammable \u2014 no open flame, ventilate, keep from heat. "
    "Store cool, dark, upright; shake before use."
)


def main() -> None:
    # Gate self-check (house template judged-artifact): the output must be
    # UTF-8 text of 1 to 1000 characters, not only white space. Fail loudly
    # instead of writing an entry the gate would refuse.
    RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= 1000:
        sys.exit(f"recipe is {len(RECIPE)} characters, outside the 1-1000 gate")
    if not RECIPE.strip():
        sys.exit("recipe is only white space")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=os.path.join(out_dir, "entry.txt"),
        help="path of the entry file to write (default: $OUTPUT_DIR/entry.txt)",
    )
    args = parser.parse_args()
    path = args.output
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Verify what landed on disk is exactly the authored recipe.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        sys.exit("verification failed: written file differs from the recipe")
    print(
        f"Wrote {len(RECIPE)} characters "
        f"({len(RECIPE.encode('utf-8'))} UTF-8 bytes) to {path}"
    )


if __name__ == "__main__":
    main()
