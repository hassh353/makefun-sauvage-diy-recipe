#!/usr/bin/env python3
"""Entry for make.fun bounty: Sauvage at Home: One DIY Recipe.

Writes one short DIY recipe that recreates the Dior Sauvage scent at home
from its public notes — Calabrian bergamot on top, Sichuan pepper, lavender
and star anise in the heart, ambroxan and vanilla at the base — as an
original inspired-by formula (not the commercial one), with measurable
proportions, the order of mixing, the maceration time, the dilution that
sets the final concentration, and the safety notes a home blender needs.
The text is printed to stdout and, when the harness provides it, also
written to /output/entry.txt.
"""
import os
import sys

RECIPE = (
    "Sauvage-Inspired Eau de Parfum, 20 ml at 15%. Concentrate (3.00 ml): "
    "ambroxan 10% solution 0.90 ml, vanilla absolute 0.48 ml, lavender oil "
    "0.60 ml, star anise oil 0.12 ml, Sichuan pepper extract 0.12 ml, "
    "bergamot oil 0.78 ml. Method: in amber glass, stir the base first "
    "(ambroxan, vanilla), add the heart (lavender, star anise, pepper), add "
    "bergamot last; pour in 17.0 ml perfumer's alcohol (95%), cap and shake "
    "30 seconds. Macerate 4 weeks in a cool dark place, shaking daily in "
    "week 1; chill 24 hours, filter through coffee paper, rest 48 hours, "
    "then bottle. Safety: patch-test on the inner arm and wait 24 hours; "
    "alcohol is flammable, so no flame and ventilate well; bergamot is "
    "phototoxic, so do not wear it in strong sun; keep away from eyes and "
    "children; store cool and dark."
)


def main() -> None:
    sys.stdout.write(RECIPE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
