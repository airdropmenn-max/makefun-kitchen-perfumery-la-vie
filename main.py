"""Kitchen Perfumery entry: inspired-by La Vie Est Belle recipe.

Writes the final recipe text to entry.txt in MAKEFUN_OUTPUT_DIR when
that environment variable is set, otherwise to /output/entry.txt.
The text is written exactly, with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "La Vie Est Belle, kitchen version — a DIY inspired by its public notes only. "
    "On a kitchen scale weigh: praline 1.8 g, vanilla 1.3 g, tonka bean 0.3 g, "
    "patchouli 0.2 g, iris 1.0 g, orange blossom 0.5 g, jasmine 0.4 g, pear 0.5 g, "
    "blackcurrant 0.2 g, perfumer's alcohol (not vodka) 2.8 g; 9.0 g total for a "
    "10 ml spray bottle. Stage one, base first: dissolve praline, vanilla, tonka "
    "and patchouli in half the alcohol until clear — patchouli is potent, keep it "
    "small. Stage two: add iris, orange blossom and jasmine, then pear and "
    "blackcurrant last, add the rest of the alcohol, cap and shake. Macerate "
    "2 weeks cool and dark, shaking daily, for a juicy opening over powdery iris "
    "and warm praline-vanilla. Patch test first: spray a little on your wrist, "
    "wait 24 hours, and stop if irritation occurs."
)


def check_entry() -> None:
    # Gate is 1-800 characters; the recipe is written with no trailing newline.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert not ENTRY.endswith("\n")


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    check_entry()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # write_text adds nothing extra, so entry.txt ends at the final period.
    path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
