# Status

Updated 25 December 2026.

## Done

- TOPMODEL step (`src/terrasim_avonside/step_topmodel.py`), rainfall module, effective
  precipitation (measured eucalypt canopy store 0.33–0.65 mm; 8.0–10.4% intercepted,
  481–494 mm/yr reaching the soil). See README.

## Done on branch `plan/tree-growth-effective-rain` (draft PR #2)

- Plan: [docs/plan_tree_growth_effective_rain.md](docs/plan_tree_growth_effective_rain.md).
- Results: [docs/tree_growth_effective_rain/REPORT.md](docs/tree_growth_effective_rain/REPORT.md),
  with figures, tables, the notebook of every cell run, the batch script and the one-line
  interception switch used on a copy of DAESimTreeCell's `tree.py`.
- Findings (runs to 24 Dec 2026, with SILO's 2026 data): no hourly rain exceeds any cell's
  infiltration cap, so infiltration excess and the wick (S2, S3) add nothing at hourly
  resolution; interception by the existing canopy and litter takes 17–27% of rain in treed
  cells, lowers root-zone water in every month and recharge by 24 mm/yr, and leaves planted
  trees 0.33–1.27 m shorter in the forested parts. 2026 was dry (442 mm to 24 Dec).
- SILO needs an email address as username; pass it as an argument, never commit it.

## Next

1. Drive storm-scale runs with the 6-minute radar series to test infiltration excess and the wick.
2. Check the README's canopy number: 8.0–10.4% at 55% cover equals the closed-canopy
   14.5–18.9% times cover, which may scale cover twice. This run fitted drying to match it.
3. Still open from earlier: `docs/avonside_effective_rain.png` and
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
