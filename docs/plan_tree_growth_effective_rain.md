# Plan: tree growth 2017–2026 at Avonside under effective rain, four scenarios

Approved by Justin on 25 December 2026. Working copy of the plan also lives as a Claude Doc
("Tree growth 2017–2026 at Avonside under effective rain, four scenarios").

## Question

How does the new effective-precipitation work (canopy store, litter store, dynamic
infiltration with water repellency, and the Eldridge & Freudenberger 2005 "ecosystem wick"
idea) change seasonal soil water and tree growth over the last ten years, using this
repo's TOPMODEL step and the DAESimTreeCell tree model?

**Feasibility: medium.** The model chain (hourly rain → canopy, litter and infiltration
filter → DAESimTreeCell, plus terrasim's TOPMODEL for seasonal soil water) can run with the
files and repos to hand. But the terms that decide the answer are unmeasured: repellency
severity, litter store, macropore gain. Nothing here can be checked against measured tree
growth, so the result is a comparison of scenarios, not a calibrated forecast.

**Cost:** 48 tree runs (4 farm parts × 3 cells × 4 scenarios). At DAESimTreeCell's 1–2 min per
10-year run, that is about 30–45 min on 2 cores. The filter and TOPMODEL runs take a few
minutes more.

**Noticed:**
- The tree model already intercepts 0.2 mm per unit LAI each wet day, close to the measured
  canopy store. The new terms that matter are the litter store and infiltration excess.
- The SILO and BARRA files end on 31 Dec 2025.
- The v1 run script and weather file are not in the DAESimTreeCell repo, so v1's heights cannot
  be reproduced exactly.

## Steps

- [ ] **Build hourly forcing for each farm part.** Split SILO daily rain (2006–2025) into hours
  using the BARRA-C2 hourly shape at the farm cell, so daily totals stay SILO's. Fetch SILO
  DataDrill for 2026 to date. Lapse temperature at 6.5 °C/km from 861 m to each part's mean
  elevation.
- [ ] **Run the surface filter per cell, hourly.** Canopy store 0.65 mm × lidar cover (Bulcock &
  Jewitt high case). Litter store from `pysoilwater.LitterLayer` (5 t/ha × 0.4 mm/t; check it
  gives about 46 mm/yr). Infiltration cap = mosaic soil capacity × LitterLayer factor, with the
  repellency valve from `RepellencyModel.from_vegetation` (sand fraction, tree fraction). No
  macropore gain on sand (Eldridge & Freudenberger 2005, coarse soils). Rain above the cap
  becomes run-off. Output daily water reaching the soil.
- [ ] **Define four rain scenarios.** S0: rain as now (the tree model's own interception).
  S1: canopy and litter filter. S2: S1 plus dynamic infiltration, with run-off lost. S3: S2
  with the grass patches' run-off sent to the trees in the same cell (the wick, upper bound).
- [ ] **Run DAESimTreeCell for every part, cell and scenario.** DAESimTreeCell aa3a6be, DAESIM
  4d889a6. Tubestock planted 1 Mar 2017, 400 stems/ha, default parameters. For each part, the
  p10, median and p90 infiltration cells. In S1–S3, the model's internal interception is
  switched off with a subclass (DAESimTreeCell not edited).
- [ ] **Run terrasim TOPMODEL for seasonal soil water.** `step_topmodel.py` on the 3 m domain
  with S0 and S2 rain. Monthly saturation deficit and water-table depth for each part.
  Offline only, not fed into the trees.
- [ ] **Test the chain.** Daily carbon and water balances close (`c_err`, `w_err`). Canopy-only
  effective rain is 481–494 mm/yr, as in the README. Litter takes about 46 mm/yr. S0 heights
  fall in a range like v1's 8.4–10 m.
- [ ] **Draw the figures and write the report.**

## Decisions taken

- **Period:** match v1 (planted Mar 2017, run to Dec 2026 using SILO's 2026 data). If the 2026
  fetch is refused, stop at Dec 2025.
- **Ground surface:** the planted tree sits in the existing litter and cover at its cell (lidar
  tree fraction), not in its own young canopy's.
- **Repellency:** pysoilwater's guessed severities (grass 0.15, trees 0.8, scaled by sand
  fraction). Other values would move S2 and S3 most.
- **Macropore gain:** off, because the soils are sandy. Turning it on would favour trees in S2
  and S3.
- **Wick share:** S3 sends all grass run-off to the trees and S2 sends none, so together they
  bracket it.
- **TOPMODEL:** used only for the seasonal soil-water answer, not coupled to the trees. Coupling
  is the bigger "next step 1" build in the DAESimTreeCell notes.

## Deliverables

- `tree_growth_effective_rain.png`: height and stem diameter 2017–2026 by part, one line per
  scenario, with a p10–p90 cell band.
- `soil_water_season.png`: monthly root-zone water and TOPMODEL deficit by part, S0 against S2.
- `tree_growth_summary.csv`: final height and diameter, yearly growth, effective rain and
  run-off for every part, cell and scenario.
- `REPORT.md`: method, results and what each assumption changes.

**Left out:** tree deaths, grazing, grass competition, calibration. The model has none of these.

## Sources behind the scenarios

- Bulcock, H.H. & Jewitt, G.P.W. (2012). Field data collection and analysis of canopy and litter
  interception in commercial forest plantations in the KwaZulu-Natal Midlands, South Africa.
  *HESS* 16, 3717–3728. doi:10.5194/hess-16-3717-2012
- Eldridge, D.J. & Freudenberger, D. (2005). Ecosystem wicks: Woodland trees enhance water
  infiltration in a fragmented agricultural landscape in eastern Australia. *Austral Ecology*
  30, 336–347. doi:10.1111/j.1442-9993.2005.01478.x
