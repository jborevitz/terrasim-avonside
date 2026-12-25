# Status

Updated 25 December 2026.

## Done

- TOPMODEL step (`src/terrasim_avonside/step_topmodel.py`), rainfall module, effective
  precipitation (measured eucalypt canopy store 0.33–0.65 mm; 8.0–10.4% intercepted,
  481–494 mm/yr reaching the soil). See README.

## In progress, branch `plan/tree-growth-effective-rain`

- Plan approved for a ten-year tree-growth comparison under four effective-rain scenarios:
  [docs/plan_tree_growth_effective_rain.md](docs/plan_tree_growth_effective_rain.md).
  Runs DAESimTreeCell (aa3a6be, DAESIM 4d889a6) for the four farm parts, with the canopy,
  litter and dynamic-infiltration filter from pysoilwater, and this repo's TOPMODEL for seasonal
  soil water. Not started computing at the time of writing.

## Next

1. Carry out the plan above and push its figures, table and report to this branch.
2. Still open from earlier: `docs/avonside_effective_rain.png` and
   `data/effective_precip/avonside_effective_precip.csv` carry the superseded 3 mm canopy result
   and await regeneration.

## Decisions

- Scenario decisions are listed in the plan (period, ground surface, repellency, no macropore
  gain on sand, wick share bracketed, TOPMODEL offline).

## Open questions for Justin

- Repellency severity, litter mass and macropore gain are guesses until the field
  measurements (disc permeameter at −40 mm and +10 mm under trees and grass, dry and wet,
  with water-drop penetration time) are made.

## Cross-repo

- Uses `pysoilwater` (LitterLayer, RepellencyModel) and `DAESimTreeCell`; neither is edited by
  this plan.
