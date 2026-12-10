# Sauvage at Home: One DIY Recipe — entry

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/hassh353/makefun-sauvage-diy-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/hassh353/makefun-sauvage-diy-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

A program that writes one short DIY recipe recreating the Dior Sauvage scent
at home from its public notes — Calabrian bergamot on top, Sichuan pepper,
lavender and star anise in the heart, ambroxan and vanilla at the base — as an
original inspired-by formula, not the commercial one. It gives the materials
with measurable proportions, the order of mixing, the maceration time, the
dilution that sets the final concentration, and the safety notes a home blender
needs. Judged pairwise by a judge model on note architecture, measurable
proportions, a followable process, and safety first.

## Run it
```sh
python3 main.py
```

It prints the recipe to stdout and, when the harness provides it, also writes
it to `/output/entry.txt` (the program/v1 harness gate: UTF-8 text).

## The entry
> Sauvage-Inspired Eau de Parfum, 20 ml at 15%. Concentrate (3.00 ml): ambroxan 10% solution 0.90 ml, vanilla absolute 0.48 ml, lavender oil 0.60 ml, star anise oil 0.12 ml, Sichuan pepper extract 0.12 ml, bergamot oil 0.78 ml. Method: in amber glass, stir the base first (ambroxan, vanilla), add the heart (lavender, star anise, pepper), add bergamot last; pour in 17.0 ml perfumer's alcohol (95%), cap and shake 30 seconds. Macerate 4 weeks in a cool dark place, shaking daily in week 1; chill 24 hours, filter through coffee paper, rest 48 hours, then bottle. Safety: patch-test on the inner arm and wait 24 hours; alcohol is flammable, so no flame and ventilate well; bergamot is phototoxic, so do not wear it in strong sun; keep away from eyes and children; store cool and dark.

Why this recipe: the note architecture follows the brief exactly (bergamot top,
pepper/lavender/anise heart, ambroxan/vanilla base) with the base mixed first
and the volatile top note added last, as a perfumer would. The arithmetic is
exact — the six concentrate parts sum to 3.00 ml, and 3.00 ml in 20.00 ml total
is a true 15% eau de parfum. Maceration is a realistic 4 weeks with daily
shaking in week 1, plus a chill-filter-rest finish. Safety covers the four
points the brief demands (patch test, flammable alcohol, ventilation, storage)
plus the real phototoxicity risk of bergamot oil, which a home blender must
know.
