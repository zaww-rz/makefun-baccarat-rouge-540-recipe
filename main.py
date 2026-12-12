"""Write the home amber-saffron perfume recipe entry.

The nine concentrate measures sum to exactly 2.00ml, so the 2ml + 8ml
dilution really is 20% — the arithmetic is part of the recipe's appeal.
"""

import os

ENTRY = (
    "Amber Saffron: an original home blend inspired by the amber-saffron "
    "style — not the commercial formula. Make 2.00ml concentrate from "
    "perfumery-supplier materials (never food flavourings), honouring each "
    "IFRA/skin limit: ambroxan 10% 0.70ml, amberwood-type accord 0.45ml, "
    "Iso E Super 0.30ml, ethyl maltol 10% 0.20ml, saffron accord 0.12ml, "
    "jasmine absolute 10% 0.08ml, cedarwood 0.06ml, fir balsam 10% 0.05ml, "
    "oakmoss 10% 0.04ml. Add in order to a clean glass vial, swirl, seal "
    "and rest 48 hours. Stir into 8ml perfumer's alcohol (20% strength) in "
    "a dark spray bottle; macerate cool and dark for 3 weeks, shaking "
    "gently twice weekly. Test on a paper strip first: saffron-jasmine "
    "sparkle, warm amberwood and ambroxan glow, fir-cedar and caramelised "
    "sugar beneath. Too sweet? Halve the ethyl maltol next batch. "
    "Patch-test 24h; stop if irritated, avoid eyes/broken skin, keep from "
    "flames and children. Wear 1-2 sprays on pulse points, don't rub; "
    "store upright, cool, dark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
